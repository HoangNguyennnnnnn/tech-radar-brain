"""Adapter embedding dùng chung — bọc fastembed (ONNX, chạy local, không cần torch).

Dùng cho auto-link (Phase 2). `fastembed` import lười để base install gọn nhẹ.
"""

from __future__ import annotations

import math
import os
from functools import lru_cache
from pathlib import Path

from .config import get_settings

# Cache model GHIM vào repo (.fastembed_cache/, đã gitignore) — KHÔNG để fastembed rơi về
# %TEMP%: Windows dọn temp xoá model.onnx → cả tầng ngữ nghĩa (T1/dedupe/evolve/cosine)
# degrade ÂM THẦM vì mọi caller đều except-pass. FASTEMBED_CACHE_PATH đặt trước vẫn thắng.
_CACHE_DIR = Path(__file__).resolve().parent.parent.parent / ".fastembed_cache"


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
    cache = os.environ.get("FASTEMBED_CACHE_PATH") or str(_CACHE_DIR)
    return TextEmbedding(model_name=name, cache_dir=cache)


def embed(texts: list[str], *, model: str | None = None) -> list[list[float]]:
    s = get_settings()
    vectors = _model(model or s.embedding_model).embed(list(texts))
    return [v.tolist() for v in vectors]


# Reranker cross-encoder OPT-IN (SB_RERANKER): đọc CẢ query lẫn doc trong 1 lượt →
# chính xác hơn bi-encoder, nhưng phải chấm từng cặp → chỉ dùng re-score top-N nhỏ.
# MiniLM-L-6 22M: nhanh trên CPU; đa ngữ kém → đo bench trước khi tin (bench-rerank).
_RERANK_DEFAULT = "Xenova/ms-marco-MiniLM-L-6-v2"


@lru_cache
def _reranker(name: str):
    from fastembed.rerank.cross_encoder import TextCrossEncoder  # lazy — cần --extra ai

    cache = os.environ.get("FASTEMBED_CACHE_PATH") or str(_CACHE_DIR)
    return TextCrossEncoder(model_name=name, cache_dir=cache)


def rerank(query: str, docs: list[str], *, model: str | None = None) -> list[float]:
    """Điểm cross-encoder query↔doc (cao = liên quan hơn; thang tuỳ model, chỉ so trong lô)."""
    if not docs:
        return []
    name = model or os.environ.get("SB_RERANKER") or _RERANK_DEFAULT
    if name in ("1", "true", "on"):
        name = _RERANK_DEFAULT
    return [float(s) for s in _reranker(name).rerank(query, list(docs))]


def embed_cached(texts: list[str], cache_path) -> list[list[float]]:
    """Embed với cache đĩa theo hash nội dung — chỉ embed text MỚI/ĐỔI.

    Dùng chung cho wiki search + auto-link → tránh embed lại toàn corpus mỗi lần (O(n²)).
    Cache tự prune entry không còn dùng. Cùng text → cùng hash → tái dùng vector.
    """
    import hashlib
    import json
    from pathlib import Path

    cache_path = Path(cache_path)
    cache: dict[str, list[float]] = {}
    if cache_path.exists():
        try:
            cache = json.loads(cache_path.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            cache = {}

    # Khoá băm gồm CẢ tên model → đổi SB_EMBEDDING_MODEL sẽ tự miss, không tái dùng
    # vector model cũ (khác số chiều → search hỏng âm thầm).
    model = get_settings().embedding_model
    hashes = [hashlib.sha1(f"{model}\x00{t}".encode()).hexdigest() for t in texts]
    miss = [i for i, h in enumerate(hashes) if h not in cache]
    if miss:
        for i, v in zip(miss, embed([texts[i] for i in miss]), strict=False):
            cache[hashes[i]] = v
        keep = set(hashes)
        cache = {h: cache[h] for h in cache if h in keep}
        try:
            cache_path.parent.mkdir(parents=True, exist_ok=True)
            cache_path.write_text(json.dumps(cache), encoding="utf-8")
        except OSError:
            pass
    return [cache[h] for h in hashes]


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b, strict=False))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0
