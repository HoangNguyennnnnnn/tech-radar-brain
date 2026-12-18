"""Adapter embedding dùng chung cho search / auto-link / wikilink / dedupe / radar.

Hai backend, `embed()` chọn theo tên model:
  • EmbeddingGemma-300M (MẶC ĐỊNH) — chạy thẳng onnxruntime (xem `_gemma_embed`).
  • fastembed (mpnet, Qwen3, mọi model registry) — cho các lựa chọn opt-in.
Mọi dep nặng (fastembed / onnxruntime / tokenizers) import LƯỜI để base install gọn nhẹ.
"""

from __future__ import annotations

import math
import os
from functools import lru_cache
from pathlib import Path

from .config import get_settings

# Cache model GHIM vào repo (.fastembed_cache/, đã gitignore) — KHÔNG để model rơi về %TEMP%:
# Windows dọn temp xoá model.onnx → cả tầng ngữ nghĩa (search/T1/dedupe/evolve/cosine) degrade
# ÂM THẦM vì mọi caller đều except-pass. FASTEMBED_CACHE_PATH đặt trước vẫn thắng.
_CACHE_DIR = Path(__file__).resolve().parent.parent.parent / ".fastembed_cache"


def _cache_dir() -> str:
    return os.environ.get("FASTEMBED_CACHE_PATH") or str(_CACHE_DIR)


# ══ Backend A — fastembed (opt-in: mpnet đa ngữ, Qwen3, hoặc bất kỳ model registry) ═══════
# Model NGOÀI registry fastembed → tự đăng ký custom trước khi load (SB_EMBEDDING_MODEL).
# Qwen3-0.6B uint8: MTEB đa ngữ ~64 (mạnh nhất <1GB, 2026), ONNX đã pool+norm sẵn trong file.
_CUSTOM_MODELS: dict[str, dict] = {
    "electroglyph/Qwen3-Embedding-0.6B-onnx-uint8": {
        "dim": 1024, "model_file": "dynamic_uint8.onnx", "size_gb": 0.65,
    },
}


def _register_custom(name: str) -> None:
    from fastembed import TextEmbedding
    from fastembed.common.model_description import ModelSource, PoolingType

    spec = _CUSTOM_MODELS[name]
    try:
        TextEmbedding.add_custom_model(
            model=name, pooling=PoolingType.DISABLED, normalization=False,
            sources=ModelSource(hf=name), dim=spec["dim"],
            model_file=spec["model_file"], size_in_gb=spec["size_gb"],
        )
    except ValueError:
        pass  # đã đăng ký trong process này — idempotent


@lru_cache
def _model(name: str):
    from fastembed import TextEmbedding  # lazy import — cần `uv sync --extra ai`

    if name in _CUSTOM_MODELS:
        _register_custom(name)
    return TextEmbedding(model_name=name, cache_dir=_cache_dir())


# ══ Backend B — EmbeddingGemma-300M (MẶC ĐỊNH 2026-07-21) ════════════════════════════════
# Encoder đa ngữ tốt nhất đã đo (docs/eval/bench-embeddinggemma.md): vá dense EN 74.5→91.0,
# JA 51.5→75.5 hit@1, nâng luôn hybrid — vượt cả mpnet lẫn Qwen3. int8 ~200MB, Apache/Gemma, $0.
# KHÔNG qua fastembed vì fastembed lấy output[0]=`last_hidden_state`, ta cần `sentence_embedding`
# (đã bake mean-pool→2 Dense Matryoshka→normalize) → chạy thẳng onnxruntime + `tokenizers`
# (cả hai đã là dep fastembed, KHÔNG thêm gì). Đo độ nhạy prompt: 'none' (KHÔNG prompt, đối xứng)
# ngang/hơn prompt asym query|doc → bỏ prompt cho gọn (query≡doc, 0 đổi call-site). Chậm hơn mpnet
# ~20% lúc embed tài liệu (1 lần, có cache); query-time không đổi.
_GEMMA_REPO = "onnx-community/embeddinggemma-300m-ONNX"
_GEMMA_ALIASES = frozenset({_GEMMA_REPO, "google/embeddinggemma-300m", "embeddinggemma"})


@lru_cache
def _gemma():
    """(tokenizer, onnxruntime session) cho EmbeddingGemma — tải 1 lần, ghim .fastembed_cache/."""
    import onnxruntime as ort
    from huggingface_hub import snapshot_download
    from tokenizers import Tokenizer

    pats = ["tokenizer.json", "onnx/model_quantized.onnx", "onnx/model_quantized.onnx_data"]

    def fetch(**kw):
        return snapshot_download(_GEMMA_REPO, cache_dir=_cache_dir(), allow_patterns=pats, **kw)

    try:  # đủ file trong cache → không gọi mạng, không in thanh tiến độ
        local = fetch(local_files_only=True)
        if not all(os.path.exists(f"{local}/{x}") for x in pats):
            raise FileNotFoundError(local)
    except Exception:  # lần đầu hoặc cache thiếu file: tải về (có thanh tiến độ)
        local = fetch()
    tok = Tokenizer.from_file(f"{local}/tokenizer.json")
    tok.enable_truncation(max_length=512)
    tok.enable_padding(pad_id=0, pad_token="<pad>")  # Gemma pad_id=0; BOS đã trong tokenizer.json
    so = ort.SessionOptions()
    so.intra_op_num_threads = os.cpu_count() or 4
    ort.set_default_logger_severity(3)  # tắt cảnh báo dò GPU (WSL không có /sys/class/drm)
    sess = ort.InferenceSession(f"{local}/onnx/model_quantized.onnx", sess_options=so,
                                providers=["CPUExecutionProvider"])
    return tok, sess


def _gemma_embed(texts: list[str], *, batch: int = 16) -> list[list[float]]:
    import numpy as np

    tok, sess = _gemma()
    out: list[list[float]] = []
    for s in range(0, len(texts), batch):
        encs = tok.encode_batch(list(texts[s:s + batch]))
        ids = np.asarray([e.ids for e in encs], dtype=np.int64)
        mask = np.asarray([e.attention_mask for e in encs], dtype=np.int64)
        se = sess.run(["sentence_embedding"],
                      {"input_ids": ids, "attention_mask": mask})[0]
        out.extend(se.astype(np.float32).tolist())
    return out


_STS_PROMPT = "task: sentence similarity | query: "


def similarity_vectors(texts: list[str]) -> list[list[float]]:
    """Vector để so 2 CÂU/TÊN với nhau. EmbeddingGemma cần task prompt STS (model card): không có
    thì 2 câu cùng nghĩa chỉ ~0.85 cosine, có prompt ~0.92. Model khác: embed nguyên văn."""
    if get_settings().embedding_model in _GEMMA_ALIASES:
        texts = [_STS_PROMPT + t for t in texts]
    return embed(texts)


def embed(texts: list[str], *, model: str | None = None) -> list[list[float]]:
    """Vector embedding cho từng text — dispatch EmbeddingGemma (onnxruntime) ↔ fastembed."""
    name = model or get_settings().embedding_model
    if name in _GEMMA_ALIASES:
        return _gemma_embed(list(texts))
    return [v.tolist() for v in _model(name).embed(list(texts))]


# ══ Reranker cross-encoder OPT-IN (SB_RERANKER) ══════════════════════════════════════════
# Đọc CẢ query lẫn doc trong 1 lượt → chính xác hơn bi-encoder, nhưng phải chấm từng cặp →
# chỉ dùng re-score top-N nhỏ. MiniLM-L-6 22M: nhanh trên CPU; đa ngữ kém → đo trước (bench-rerank).
_RERANK_DEFAULT = "Xenova/ms-marco-MiniLM-L-6-v2"


@lru_cache
def _reranker(name: str):
    from fastembed.rerank.cross_encoder import TextCrossEncoder  # lazy — cần --extra ai

    return TextCrossEncoder(model_name=name, cache_dir=_cache_dir())


def rerank(query: str, docs: list[str], *, model: str | None = None) -> list[float]:
    """Điểm cross-encoder query↔doc (cao = liên quan hơn; thang tuỳ model, chỉ so trong lô)."""
    if not docs:
        return []
    name = model or os.environ.get("SB_RERANKER") or _RERANK_DEFAULT
    if name in ("1", "true", "on"):
        name = _RERANK_DEFAULT
    return [float(s) for s in _reranker(name).rerank(query, list(docs))]


# ══ Cache đĩa theo hash nội dung + tiện ích ══════════════════════════════════════════════
def embed_cached(texts: list[str], cache_path) -> list[list[float]]:
    """Embed với cache đĩa theo hash nội dung — chỉ embed text MỚI/ĐỔI.

    Dùng chung cho wiki search + auto-link → tránh embed lại toàn corpus mỗi lần (O(n²)).
    Cache tự prune entry không còn dùng. Cùng text → cùng hash → tái dùng vector.

    Lưu SQLite cạnh `cache_path` (`.embcache.json` → `.embcache.sqlite`, vector float32 — model trả
    float32 nên không mất chính xác): chỉ ĐỌC đúng các hash cần, chỉ GHI phần thiếu. Bản JSON cũ
    phải nạp NGUYÊN KHỐI mỗi query và ghi lại cả file mỗi lần miss (radar-vault: 24 MB). File JSON
    cũ được nhập một lần rồi bỏ qua.
    """
    import hashlib

    # Khoá băm gồm CẢ tên model → đổi SB_EMBEDDING_MODEL sẽ tự miss, không tái dùng
    # vector model cũ (khác số chiều → search hỏng âm thầm).
    model = get_settings().embedding_model
    hashes = [hashlib.sha1(f"{model}\x00{t}".encode()).hexdigest() for t in texts]
    try:
        con = _vec_store(Path(cache_path))
    except Exception:  # noqa: BLE001 — cache hỏng/không ghi được → embed thẳng, không chặn search
        return embed(list(texts)) if texts else []
    try:
        cache = _vec_get(con, list(dict.fromkeys(hashes)))
        miss = [i for i, h in enumerate(hashes) if h not in cache]
        if miss:
            for i, v in zip(miss, embed([texts[i] for i in miss]), strict=False):
                cache[hashes[i]] = v
            _vec_put(con, {hashes[i]: cache[hashes[i]] for i in miss}, keep=set(hashes))
        return [cache[h] for h in hashes]
    finally:
        con.close()


def _vec_store(json_path: Path):
    """Mở (tạo) kho vector SQLite cạnh `json_path`; lần đầu nhập file JSON cũ nếu có."""
    import json
    import sqlite3

    db = json_path.with_suffix(".sqlite")
    db.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(db, timeout=10)
    try:
        con.execute("PRAGMA journal_mode=WAL")
        con.execute("CREATE TABLE IF NOT EXISTS vecs(h TEXT PRIMARY KEY, v BLOB)")
        if json_path.exists() and con.execute("SELECT 1 FROM vecs LIMIT 1").fetchone() is None:
            try:
                old = json.loads(json_path.read_text(encoding="utf-8"))
            except (ValueError, OSError):
                old = {}
            _vec_put(con, old, keep=None)
    except sqlite3.DatabaseError:
        con.close()
        db.unlink(missing_ok=True)                 # cache hỏng → bỏ, lần sau dựng lại
        raise
    return con


def _vec_get(con, hashes: list[str]) -> dict[str, list[float]]:
    import numpy as np

    out: dict[str, list[float]] = {}
    for s in range(0, len(hashes), 500):
        chunk = hashes[s:s + 500]
        for h, blob in con.execute(
                f"SELECT h, v FROM vecs WHERE h IN ({','.join('?' * len(chunk))})", chunk):
            out[h] = np.frombuffer(blob, dtype=np.float32).tolist()
    return out


def _vec_put(con, items: dict[str, list[float]], *, keep: set[str] | None) -> None:
    """Ghi vector mới; `keep` ≠ None → prune hash không còn dùng (như bản JSON cũ)."""
    import numpy as np

    with con:
        con.executemany("INSERT OR REPLACE INTO vecs VALUES(?, ?)", [
            (h, np.asarray(v, dtype=np.float32).tobytes()) for h, v in items.items()])
        if keep is not None:
            con.execute("CREATE TEMP TABLE IF NOT EXISTS keep(h TEXT PRIMARY KEY)")
            con.execute("DELETE FROM keep")
            con.executemany("INSERT OR IGNORE INTO keep VALUES(?)", [(h,) for h in keep])
            con.execute("DELETE FROM vecs WHERE h NOT IN (SELECT h FROM keep)")


def similar_pairs(vecs, threshold: float, *, block: int = 1024) -> list[tuple[int, int, float]]:
    """Mọi cặp (i, j), i < j, có cosine ≥ `threshold`, theo thứ tự (i, j) tăng dần — như vòng lồng
    `for i: for j > i` cũ nên sort ổn định phía caller cho đúng thứ tự cũ.

    Vì sao: dream (`weak_ties`), dedupe (`find_duplicates`), dedupe chủ đề radar so TỪNG CẶP bằng
    `cosine` thuần Python — 1.537 trang ≈ 1,1 triệu cặp ≈ 2 phút; 10k trang: hàng giờ.
    Ở đây: chuẩn hoá 1 lần, nhân ma trận theo khối (bộ nhớ O(block × N)), float64 để ngưỡng khớp
    phép tính cũ.
    """
    import numpy as np

    m = np.asarray(vecs, dtype=np.float64)
    if m.ndim != 2 or len(m) < 2:
        return []
    m = m / np.where((nrm := np.linalg.norm(m, axis=1, keepdims=True)) == 0, 1.0, nrm)
    out: list[tuple[int, int, float]] = []
    for s in range(0, len(m), block):
        sims = m[s:s + block] @ m.T
        for r, c in zip(*np.nonzero(sims >= threshold), strict=True):
            if c > s + r:
                out.append((s + int(r), int(c), float(sims[r, c])))
    return out


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b, strict=False))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0
