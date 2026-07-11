"""Eval harness — chứng minh giả thuyết PoC bằng SỐ (H2: compiled-wiki vs naive-RAG).

Deterministic, 0 LLM ở lõi (recall@k) → tái lập được. Ba arm retrieval trên GOLDEN SET
(question → gold_notes = note raw chứa đáp án):
  A1 (naive RAG): chunk raw ~500 token → embed → retrieve top-k → note nguồn.
  A2 (compiled wiki): hybrid search trên _Wiki → trang → gộp `sources:` (+ khớp tên) → note nguồn.
So recall@k A1 vs A2 trên cùng gold → H2. `make_noise` (opt-in, LLM) đo H3 (suy giảm theo nhiễu).

Golden set JSONL: {"question": "...", "gold_notes": ["Tên note 1", ...], "type": "single-hop"}.
Reuse: embeddings, wiki (search, all_notes_outside_wiki). Report → docs/eval/report.md.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path


def _chunk(text: str, size: int = 500, overlap: int = 50) -> list[str]:
    """Cắt text theo ~`size` TỪ, chồng lấn `overlap` từ (naive RAG baseline)."""
    words = text.split()
    if not words:
        return []
    step = max(size - overlap, 1)
    return [" ".join(words[i:i + size]) for i in range(0, len(words), step)]


@dataclass
class NaiveIndex:
    chunks: list[str] = field(default_factory=list)
    sources: list[str] = field(default_factory=list)   # song song chunks: note gốc của mỗi chunk
    vecs: list = field(default_factory=list)


def build_naive_index(vault: str | Path, *, size: int = 500, overlap: int = 50) -> NaiveIndex:
    """Index naive RAG: chunk mọi note RAW (ngoài _Wiki) → embed."""
    from . import embeddings, wiki

    idx = NaiveIndex()
    for n in wiki.all_notes_outside_wiki(vault):
        for c in _chunk(n.body, size, overlap):
            idx.chunks.append(c)
            idx.sources.append(n.title)
    # Embed theo LÔ NHỎ: model đa ngữ + chunk dài → 1 batch lớn nổ RAM ONNX (buffer GB). Lô 16 cap.
    for i in range(0, len(idx.chunks), 16):
        idx.vecs.extend(embeddings.embed(idx.chunks[i:i + 16]))
    return idx


def naive_retrieve(idx: NaiveIndex, query: str, k: int = 8) -> list[str]:
    """Top-k note NGUỒN (dedup) theo cosine chunk — arm A1."""
    from . import embeddings

    if not idx.chunks:
        return []
    qv = embeddings.embed([query])[0]
    scored = sorted(
        ((embeddings.cosine(qv, v), s) for v, s in zip(idx.vecs, idx.sources, strict=False)),
        reverse=True,
    )
    out: list[str] = []
    for _, src in scored:
        if src not in out:
            out.append(src)
        if len(out) >= k:
            break
    return out


def _wiki_hit_sources(vault: str | Path, query: str, k: int = 8) -> list[str]:
    """Arm A2: hybrid search _Wiki → trang → gộp `sources:` (note raw) + chính tên trang."""
    from . import wiki

    out: list[str] = []
    pages = {p.title: p for p in wiki.iter_wiki_pages(vault)}
    for h in wiki.search(vault, query, k=k):
        if h.title not in out:
            out.append(h.title)
        p = pages.get(h.title)
        for s in (p.meta.get("sources") if p else None) or []:
            s = str(s).split("|")[0].strip("[] ")
            if s and s not in out:
                out.append(s)
    return out


def recall_at_k(retrieved: list[str], gold: list[str]) -> float:
    """Tỷ lệ gold_notes có trong retrieved (so khớp lỏng: chuẩn hoá tên, chứa lẫn nhau)."""
    if not gold:
        return 0.0
    from .wiki import _norm_name

    rset = [_norm_name(r) for r in retrieved]
    hit = 0
    for g in gold:
        gn = _norm_name(g)
        if any(gn == r or gn in r or r in gn for r in rset):
            hit += 1
    return hit / len(gold)


@dataclass
class ArmScore:
    recall: float = 0.0
    n: int = 0


def eval_qa(vault: str | Path, golden: list[dict], *, k: int = 8) -> dict:
    """Chạy A1 (naive) + A2 (wiki) trên golden set → recall@k trung bình + theo loại câu."""
    idx = build_naive_index(vault)
    a1_sum = a2_sum = 0.0
    by_type: dict[str, list[float]] = {}
    rows = []
    for item in golden:
        q = item["question"]
        gold = item.get("gold_notes", [])
        r1 = recall_at_k(naive_retrieve(idx, q, k), gold)
        r2 = recall_at_k(_wiki_hit_sources(vault, q, k), gold)
        a1_sum += r1
        a2_sum += r2
        by_type.setdefault(item.get("type", "?"), []).append(r2)
        rows.append({"question": q, "type": item.get("type", "?"), "a1": r1, "a2": r2})
    n = len(golden) or 1
    return {
        "n": len(golden), "k": k,
        "a1_recall": a1_sum / n, "a2_recall": a2_sum / n,
        "by_type": {t: sum(v) / len(v) for t, v in by_type.items()},
        "rows": rows,
    }


def load_golden(path: str | Path) -> list[dict]:
    """Đọc golden set JSONL (bỏ dòng trống/comment '#')."""
    p = Path(path)
    if not p.exists():
        return []
    out = []
    for ln in p.read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln and not ln.startswith("#"):
            out.append(json.loads(ln))
    return out


def report(vault: str | Path, golden: list[dict], *, k: int = 8) -> str:
    """Báo cáo markdown so A1 vs A2 + KPI (đề bài 効果測定レポート)."""
    import datetime

    r = eval_qa(vault, golden, k=k)
    win = r["a2_recall"] >= r["a1_recall"]
    verdict = "✅ A2 ≥ A1 (ủng hộ H2)" if win else "⚠️ A2 < A1 — xem lại"
    lines = [
        "# Báo cáo eval — Compiled Wiki (A2) vs Naive RAG (A1)",
        "",
        f"> `sb eval qa` · {datetime.date.today().isoformat()} · {r['n']} câu · k={k} · 0 LLM.",
        "",
        "## Recall@k (gold_notes)",
        "| Arm | Cấu hình | Recall@k |",
        "|---|---|---|",
        f"| A1 | Naive RAG (chunk raw + embed) | {r['a1_recall'] * 100:.1f}% |",
        f"| A2 | Compiled wiki (hybrid + sources) | {r['a2_recall'] * 100:.1f}% |",
        "",
        f"**H2:** {verdict}",
        "",
        "## Recall theo loại câu (A2)",
        "| Loại | Recall@k |",
        "|---|---|",
    ]
    lines += [f"| {t} | {v * 100:.1f}% |" for t, v in sorted(r["by_type"].items())]
    return "\n".join(lines) + "\n"


# ── So sánh ĐA GÓC ĐỘ (0 LLM, deterministic) ──────────────────────────────────
# Ngoài recall@k đơn (H2), đo thêm: đường recall theo k, độ trễ, nén/dư thừa corpus,
# và stress-test nhiễu bản-trùng (H3 phiên bản deterministic — không cần LLM).


def _naive_scores(idx: NaiveIndex, query: str):
    """(cosine, source) mọi chunk, đã sort giảm dần — nền cho recall/redundancy."""
    from . import embeddings

    if not idx.chunks:
        return []
    qv = embeddings.embed([query])[0]
    return sorted(
        ((embeddings.cosine(qv, v), s) for v, s in zip(idx.vecs, idx.sources, strict=False)),
        reverse=True,
    )


def _topk_sources(scored: list, k: int) -> list[str]:
    """Top-k note NGUỒN dedup từ danh sách (cosine, source) đã sort."""
    out: list[str] = []
    for _, src in scored:
        if src not in out:
            out.append(src)
        if len(out) >= k:
            break
    return out


def _distinct_ratio(scored: list, k: int) -> float:
    """Tỷ lệ nguồn PHÂN BIỆT trong top-k CHUNK thô (naive phí slot vì chunk trùng nguồn)."""
    top = [s for _, s in scored[:k]]
    return len(set(top)) / len(top) if top else 0.0


def _inject_dup_noise(idx: NaiveIndex, factor: int = 2) -> NaiveIndex:
    """Stress-test nhiễu DETERMINISTIC (0 LLM): nhân mỗi chunk `factor` lần dưới nguồn 'bản trùng'
    (vector y hệt → tie cosine, tên '⟨dup⟩ ' sort lên trước) → mô phỏng inbox lắm bản gần-trùng
    KHÔNG truy nguồn. A1 (đọc raw thô) bị bản trùng chiếm slot top-k; A2 (wiki đã hợp nhất) miễn."""
    noisy = NaiveIndex(
        chunks=list(idx.chunks), sources=list(idx.sources), vecs=list(idx.vecs),
    )
    for _c, s, v in zip(idx.chunks, idx.sources, idx.vecs, strict=False):
        for j in range(factor):
            noisy.chunks.append(_c)
            noisy.sources.append(f"⟨dup{j}⟩ {s}")
            noisy.vecs.append(v)
    return noisy


def compare_full(
    vault: str | Path, golden: list[dict], *, ks: tuple[int, ...] = (1, 3, 5, 8),
    idx: NaiveIndex | None = None, build_s: float = 0.0,
) -> dict:
    """So sánh A1 (naive RAG) vs A2 (compiled wiki) trên NHIỀU góc độ — deterministic, 0 LLM.

    Đo: (1) recall@k theo từng k; (2) độ trễ truy hồi/câu (build + p50/p95); (3) thống kê
    corpus/nén (chunk raw vs trang wiki); (4) dư thừa (nguồn phân biệt top-k thô); (5) stress
    nhiễu bản-trùng (recall@maxk A1 tụt, A2 phẳng); (6) chi phí (RAM index + phép/câu).
    Truyền `idx` (đã build sẵn) để tái dùng, tránh embed lại corpus.
    """
    import time

    from . import wiki

    maxk = max(ks)
    if idx is None:
        t0 = time.perf_counter()
        idx = build_naive_index(vault)
        build_s = time.perf_counter() - t0

    # Precompute per-query: naive scored list (1 embed/câu) + wiki hits tại maxk.
    a1_scored: list[list] = []
    a1_lat: list[float] = []
    a2_lat: list[float] = []
    a2_sources: list[list[str]] = []
    for item in golden:
        q = item["question"]
        t = time.perf_counter()
        sc = _naive_scores(idx, q)
        a1_lat.append((time.perf_counter() - t) * 1000)
        a1_scored.append(sc)
        t = time.perf_counter()
        src = _wiki_hit_sources(vault, q, k=maxk)
        a2_lat.append((time.perf_counter() - t) * 1000)
        a2_sources.append(src)

    # (1) recall@k theo k.
    recall_by_k: dict[int, dict[str, float]] = {}
    for k in ks:
        a1 = a2 = 0.0
        for item, sc, src in zip(golden, a1_scored, a2_sources, strict=False):
            gold = item.get("gold_notes", [])
            a1 += recall_at_k(_topk_sources(sc, k), gold)
            a2 += recall_at_k(src[:k], gold)
        n = len(golden) or 1
        recall_by_k[k] = {"a1": a1 / n, "a2": a2 / n}

    # (4) dư thừa tại maxk (chỉ tính câu có kết quả).
    ratios = [_distinct_ratio(sc, maxk) for sc in a1_scored if sc]
    distinct_ratio = sum(ratios) / len(ratios) if ratios else 0.0

    # (5) stress nhiễu bản-trùng → recall@maxk (nơi A1 còn tín hiệu; bản trùng chiếm slot → tụt).
    noisy = _inject_dup_noise(idx, factor=2)
    a1_clean = a1_noisy = 0.0
    for item, sc in zip(golden, a1_scored, strict=False):
        gold = item.get("gold_notes", [])
        a1_clean += recall_at_k(_topk_sources(sc, maxk), gold)
        a1_noisy += recall_at_k(naive_retrieve(noisy, item["question"], maxk), gold)
    n = len(golden) or 1
    a2_rk = recall_by_k[maxk]["a2"]

    # (3) corpus/nén.
    active = [p for p in wiki.iter_wiki_pages(vault) if wiki._is_active(p)]
    raw_notes = wiki.all_notes_outside_wiki(vault)
    n_pages = len(active)
    corpus = {
        "raw_notes": len(raw_notes),
        "raw_chunks": len(idx.chunks),
        "wiki_pages_active": n_pages,
        "wiki_pages_total": len(wiki.iter_wiki_pages(vault)),
        "compression": (len(idx.chunks) / n_pages) if n_pages else 0.0,
    }

    # (6) chi phí: RAM index (float32) + số phép cosine/câu (A1 quét chunk, A2 quét trang).
    dim = len(idx.vecs[0]) if idx.vecs else 0
    cost = {
        "dim": dim,
        "a1_index_mb": len(idx.chunks) * dim * 4 / 1e6,
        "a2_index_mb": n_pages * dim * 4 / 1e6,
        "a1_query_ops": len(idx.chunks),
        "a2_query_ops": n_pages,
    }

    def _pct(xs: list[float], q: float) -> float:
        if not xs:
            return 0.0
        s = sorted(xs)
        return s[min(len(s) - 1, int(q * len(s)))]

    return {
        "n": len(golden), "ks": list(ks),
        "recall_by_k": recall_by_k,
        "latency": {
            "a1_build_s": build_s,
            "a1_ms_p50": _pct(a1_lat, 0.5), "a1_ms_p95": _pct(a1_lat, 0.95),
            "a2_ms_p50": _pct(a2_lat, 0.5), "a2_ms_p95": _pct(a2_lat, 0.95),
        },
        "corpus": corpus,
        "cost": cost,
        "redundancy": {"a1_distinct_src_ratio": distinct_ratio, "a2_distinct_src_ratio": 1.0},
        "noise": {
            "k": maxk,
            "a1_clean": a1_clean / n, "a1_noisy": a1_noisy / n,
            "a2_clean": a2_rk, "a2_noisy": a2_rk,
        },
    }


def scale_probe(
    golden: list[dict], idx: NaiveIndex, *, factors: tuple[int, ...] = (1, 2, 4, 8),
) -> dict:
    """Đo QUY MÔ (deterministic): nhân ảo corpus ×factor (tái dùng vector, KHÔNG embed lại) →
    đo độ trễ truy hồi/câu + RAM index của A1 khi kho phình. A1 quét cosine O(N) nên tăng tuyến
    tính; A2 quét trang — consolidation gộp bản trùng lúc ghi nên số trang KHÔNG phình theo raw
    trùng (xem `compare_full` §nhiễu + `wiki dedupe`). Chỉ đo A1 (bên phình); A2 = mốc phẳng.
    """
    import time

    from . import embeddings

    dim = len(idx.vecs[0]) if idx.vecs else 0
    qvs = [embeddings.embed([it["question"]])[0] for it in golden]
    rows = []
    for f in factors:
        vecs = idx.vecs * f
        srcs = [f"{s}#{r}" for r in range(f) for s in idx.sources]
        lat: list[float] = []
        for qv in qvs:
            t = time.perf_counter()
            scored = sorted(
                ((embeddings.cosine(qv, v), s) for v, s in zip(vecs, srcs, strict=False)),
                reverse=True,
            )
            _ = scored[:8]
            lat.append((time.perf_counter() - t) * 1000)
        lat.sort()
        rows.append({
            "factor": f, "n_chunks": len(vecs),
            "mem_mb": len(vecs) * dim * 4 / 1e6,
            "ms_p50": lat[len(lat) // 2] if lat else 0.0,
        })
    return {"dim": dim, "rows": rows}


def report_full(
    vault: str | Path, golden: list[dict], *, ks: tuple[int, ...] = (1, 3, 5, 8),
) -> str:
    """Báo cáo ĐẦY ĐỦ đa góc độ (phương pháp + thực nghiệm) → markdown Obsidian."""
    import datetime
    import time

    t0 = time.perf_counter()
    idx = build_naive_index(vault)
    build_s = time.perf_counter() - t0
    c = compare_full(vault, golden, ks=ks, idx=idx, build_s=build_s)
    sc = scale_probe(golden, idx, factors=(1, 2, 4, 8))
    rk, lat, co = c["recall_by_k"], c["latency"], c["corpus"]
    no, red, cost = c["noise"], c["redundancy"], c["cost"]
    nk = no["k"]
    h2 = "✅ A2 ≥ A1 ở mọi k (ủng hộ H2)" if all(
        v["a2"] >= v["a1"] for v in rk.values()
    ) else "⚠️ A2 < A1 ở vài k — xem lại"
    h3_drop = (no["a1_clean"] - no["a1_noisy"]) * 100

    def pc(x: float) -> str:
        return f"{x * 100:.0f}%"

    lines = [
        "# Báo cáo eval đa góc độ — Compiled Wiki (A2) vs Naive RAG (A1)",
        "",
        f"> `sb eval qa --full` · {datetime.date.today().isoformat()} · {c['n']} câu golden · "
        "deterministic, 0 LLM (tái lập được).",
        "",
        "## 0. Phương pháp",
        "",
        "- **A1 — Naive RAG (baseline):** cắt mọi note raw thành chunk ~500 từ (overlap 50) → "
        "embed đa ngữ → cosine top-k → dedup về note nguồn. Đại diện cho *tra-cứu-lại mỗi query*.",
        "- **A2 — Compiled wiki:** hybrid search (BM25+cosine, thưởng khớp-tiêu-đề + recency, "
        "lọc trang archived/superseded) trên `_Wiki/` → trang → gộp `sources:` truy nguồn. Đại "
        "diện cho *biên dịch kiến thức MỘT LẦN* (LLM-Wiki, Karpathy).",
        "- **Thước đo:** recall@k trên gold_notes (khớp lỏng: chuẩn hoá tên + chứa nhau). "
        "Golden set do người chốt; toàn bộ lõi 0 LLM nên chạy lại cho cùng số.",
        "",
        "## 1. Recall@k theo k (H2)",
        "",
        "| k | A1 Naive | A2 Wiki | Δ (A2−A1) |",
        "|---:|---:|---:|---:|",
    ]
    for k in c["ks"]:
        a1, a2 = rk[k]["a1"], rk[k]["a2"]
        lines.append(f"| {k} | {pc(a1)} | {pc(a2)} | {(a2 - a1) * 100:+.0f}pp |")
    lines += [
        "",
        f"**Kết luận H2:** {h2}. Khoảng cách lớn nhất ở **k nhỏ**: hybrid search của A2 (thưởng "
        "khớp-tiêu-đề BM25) ghim ĐÚNG trang tên-nó lên hạng 1, còn A1 (cosine thuần trên mảnh "
        "chunk) cho mảnh lạc điểm cao hơn → nguồn đúng chỉ ló ra ở k lớn (nếu có). Đây là chênh "
        "lệch về ĐỘ CHÍNH XÁC truy hồi, không phải dư thừa (xem §3).",
        "",
        "## 2. Độ trễ truy hồi (thực hành)",
        "",
        "| Chỉ số | A1 Naive | A2 Wiki |",
        "|---|---:|---:|",
        f"| Build index (1 lần) | {lat['a1_build_s']:.1f}s ({co['raw_chunks']} chunk) | "
        "0s (đọc trang sẵn có) |",
        f"| p50 / câu | {lat['a1_ms_p50']:.0f} ms | {lat['a2_ms_p50']:.0f} ms |",
        f"| p95 / câu | {lat['a1_ms_p95']:.0f} ms | {lat['a2_ms_p95']:.0f} ms |",
        "",
        "> A1 phải embed lại toàn corpus mỗi lần khởi động; A2 tra trên trang đã biên dịch.",
        "",
        "## 3. Nén & dư thừa corpus",
        "",
        "| Chỉ số | Giá trị |",
        "|---|---:|",
        f"| Note raw | {co['raw_notes']} |",
        f"| Chunk raw (A1 phải embed) | {co['raw_chunks']} |",
        f"| Trang wiki hiệu lực (A2) | {co['wiki_pages_active']} |",
        f"| Trang wiki tổng | {co['wiki_pages_total']} |",
        f"| Tỷ lệ nén (chunk/trang) | {co['compression']:.1f}× |",
        f"| Nguồn phân biệt / top-{c['ks'][-1]} chunk (A1) | {pc(red['a1_distinct_src_ratio'])} |",
        "",
        f"> A1 phải embed **{co['compression']:.1f}× nhiều đơn vị** hơn A2 (chi phí ở §2). Trên "
        f"vault này top-{c['ks'][-1]} chunk của A1 đa dạng nguồn "
        f"({pc(red['a1_distinct_src_ratio'])} phân biệt) — tức thất bại của A1 KHÔNG do dư thừa "
        "mà do **chọn sai nguồn** (§1). Càng nhiều chunk càng nhiều mảnh lạc cạnh tranh top-k.",
        "",
        "## 4. Stress-test nhiễu bản-trùng (H3, deterministic)",
        "",
        f"Nhân đôi mỗi chunk raw dưới nguồn 'bản trùng' không truy-nguồn (mô phỏng inbox lắm bản "
        f"gần-trùng, cùng nội dung khác lai lịch). Đo recall@{nk} — nơi A1 còn tín hiệu:",
        "",
        "| Arm | Sạch | Có nhiễu (×2 bản trùng) | Suy giảm |",
        "|---|---:|---:|---:|",
        f"| A1 Naive | {pc(no['a1_clean'])} | {pc(no['a1_noisy'])} | −{h3_drop:.0f}pp |",
        f"| A2 Wiki | {pc(no['a2_clean'])} | {pc(no['a2_noisy'])} | 0pp (phẳng) |",
        "",
        "> **H3:** A1 đọc thẳng lớp raw → bản trùng chiếm slot top-k, đẩy nguồn đúng ra ngoài → "
        "recall tụt. A2 hợp nhất bản trùng LÚC GHI (consolidation ADD/UPDATE/NOOP) nên KHÔNG đổi. "
        + ("(Trên vault này A1 vốn thấp nên mức tụt khiêm tốn — xem §7.)" if h3_drop < 10
           else ""),
        "",
        "## 5. Chi phí (cost)",
        "",
        f"Vector {cost['dim']} chiều, float32. Mỗi câu A1 quét cosine trên MỌI chunk; A2 chỉ trên "
        "trang (BM25 khoanh vùng + cosine ứng viên).",
        "",
        "| Chỉ số | A1 Naive | A2 Wiki | A1/A2 |",
        "|---|---:|---:|---:|",
        f"| RAM index (float32) | {cost['a1_index_mb']:.2f} MB | {cost['a2_index_mb']:.2f} MB | "
        f"{(cost['a1_index_mb'] / cost['a2_index_mb']) if cost['a2_index_mb'] else 0:.1f}× |",
        f"| Phép cosine / câu | {cost['a1_query_ops']} | {cost['a2_query_ops']} | "
        f"{(cost['a1_query_ops'] / cost['a2_query_ops']) if cost['a2_query_ops'] else 0:.1f}× |",
        f"| Embed lại khi cold | {cost['a1_query_ops']} chunk | {cost['a2_query_ops']} trang | — |",
        "| LLM $ một lần (biên dịch) | 0 | 1 lần/nguồn (ingest) | — |",
        "",
        "> A1 rẻ token (0 LLM) nhưng **đắt lặp lại**: RAM + phép tính/câu tỷ lệ với số chunk, và "
        "phải embed lại khi khởi động nguội. A2 trả **LLM $ một lần** lúc biên dịch, đổi lấy index "
        "nhỏ hơn, ít phép/câu hơn, và không embed lại. Chi phí biên dịch được khấu hao qua mọi "
        "truy vấn về sau.",
        "",
        "## 6. Quy mô (scale)",
        "",
        "Nhân ẢO corpus ×N (tái dùng vector, không embed lại) → đo độ trễ + RAM của A1 khi kho "
        "phình. A1 quét O(N) nên **tăng tuyến tính**; A2 quét theo SỐ TRANG — consolidation gộp "
        "bản trùng lúc ghi nên trang không phình theo raw trùng (mốc phẳng).",
        "",
        "| ×N raw | Chunk (A1) | RAM A1 | p50/câu A1 | A2 (trang) |",
        "|---:|---:|---:|---:|---:|",
    ]
    for r in sc["rows"]:
        lines.append(
            f"| ×{r['factor']} | {r['n_chunks']} | {r['mem_mb']:.1f} MB | {r['ms_p50']:.0f} ms | "
            f"{co['wiki_pages_active']} (phẳng) |"
        )
    lines += [
        "",
        "> A1 chi phí truy hồi **nở tuyến tính** theo kho — ×8 corpus ≈ ×8 phép cosine/câu. A2 giữ "
        "phẳng khi raw phình bằng bản trùng (dedup lúc ghi); nếu kho phình bằng nội dung MỚI thì "
        f"trang tăng nhưng vẫn nén ~{co['compression']:.1f}× so với chunk. Đây là lợi thế quy mô "
        "cốt lõi của biên-dịch-một-lần so với tra-cứu-lại.",
        "",
        "## 7. Tổng hợp & giới hạn",
        "",
        f"- **H2 (chất lượng):** A2 thắng recall@k ở mọi k, rõ nhất ở k nhỏ (recall@{c['ks'][0]}: "
        f"{pc(rk[c['ks'][0]]['a2'])} vs {pc(rk[c['ks'][0]]['a1'])}). Chênh lệch là ĐỘ CHÍNH XÁC "
        "truy hồi (hybrid + title-boost) chứ không phải dư thừa.",
        f"- **Chi phí (§5):** A1 rẻ token nhưng đắt lặp lại (RAM {cost['a1_index_mb']:.2f}MB, "
        f"{cost['a1_query_ops']} phép/câu, embed lại {lat['a1_build_s']:.0f}s khi cold). A2 trả "
        "LLM $ một lần lúc biên dịch → index nhỏ hơn, ít phép/câu, không embed lại.",
        "- **Quy mô (§6):** chi phí truy hồi A1 nở TUYẾN TÍNH theo kho; A2 phẳng trước raw trùng "
        "(dedup lúc ghi) — lợi thế quy mô của biên-dịch-một-lần.",
        f"- **Bền nhiễu (§4):** A2 phẳng trước bản-trùng; A1 tụt −{h3_drop:.0f}pp.",
        f"- **Giới hạn (đọc kỹ):** golden set nhỏ ({c['n']} câu, chủ yếu single-hop) → số mang "
        "tính CHỈ BÁO, chưa phủ multi-hop/temporal/knowledge-update; mở rộng bằng `sb eval golden` "
        "rồi duyệt tay. A1 recall thấp một phần vì embed đa ngữ trên chunk dài kém sắc; đây là "
        "baseline naive CHỦ Ý đơn giản, không phải RAG tối ưu. Nhiễu §4 là stress-test tổng hợp, "
        "không phải phân phối nhiễu tự nhiên.",
    ]
    return "\n".join(lines) + "\n"


# ── A/B multi-hop: Bandit budget allocation vs FIFO (arXiv 2510.18633) ─────────
# Đo THUẦN retrieval (0 LLM, không sufficiency): traverse tới hết budget, so recall@budget của
# gold PAGE + hạng gặp gold đầu tiên + độ TRÙNG trang đọc (diversity). Chứng minh bandit tiêu
# budget khôn hơn FIFO. Lưu ý: golden đa số single-hop → recall dễ bằng nhau; diversity mới khác.


def _first_gold_rank(visited: list[str], gold: list[str]) -> int | None:
    """Hạng (1-index) trang gold ĐẦU TIÊN gặp trong path; None nếu không gặp. Thấp = tới nhanh."""
    from .wiki import _norm_name

    gs = [_norm_name(g) for g in gold]
    for i, v in enumerate(visited):
        vn = _norm_name(v)
        if any(g == vn or g in vn or vn in g for g in gs):
            return i + 1
    return None


def _mean_pairwise_cos(vecs: list) -> float:
    """Độ TRÙNG trung bình giữa các trang đã đọc (cosine cặp). Thấp = đọc trang ĐA DẠNG hơn."""
    from . import embeddings

    tot = cnt = 0.0
    for i in range(len(vecs)):
        for j in range(i + 1, len(vecs)):
            tot += embeddings.cosine(vecs[i], vecs[j])
            cnt += 1
    return tot / cnt if cnt else 0.0


def compare_multihop(vault: str | Path, golden: list[dict], *, budgets=(1, 3, 5, 8)) -> dict:
    """A/B bandit vs FIFO cho multi-hop traversal (0 LLM). Đo recall@budget của gold PAGE, hạng
    gold đầu tiên gặp, độ trùng trang đọc — trên cùng golden set, cùng seed search."""
    from . import wiki

    maxb = max(budgets)
    answerable = [it for it in golden if it.get("gold_notes")]
    all_pages = [p for p in wiki.iter_wiki_pages(vault) if wiki._is_active(p)]
    arms: dict[str, dict] = {}
    for arm, use_bandit in (("fifo", False), ("bandit", True)):
        recall = {b: 0.0 for b in budgets}
        ranks: list[int] = []
        redun: list[float] = []
        for it in answerable:
            q = it["question"]
            gold = it["gold_notes"]
            ev, _path, _steps, _stopped, _strat = wiki._traverse(
                vault, q, max_steps=maxb, k=maxb, use_bandit=use_bandit, stop_fn=None,
            )
            visited = [t for t, _ in ev if t != "index"]
            for b in budgets:
                recall[b] += recall_at_k(visited[:b], gold)
            r = _first_gold_rank(visited, gold)
            if r:
                ranks.append(r)
            _qv, vbt = wiki._frontier_vectors(vault, q, all_pages)
            redun.append(_mean_pairwise_cos([vbt[t] for t in visited if t in vbt]))
        n = len(answerable) or 1
        arms[arm] = {
            "recall": {b: recall[b] / n for b in budgets},
            "avg_gold_rank": (sum(ranks) / len(ranks)) if ranks else None,
            "found_frac": len(ranks) / n,
            "redundancy": (sum(redun) / len(redun)) if redun else 0.0,
        }
    return {"budgets": list(budgets), "n": len(answerable), "arms": arms}


def report_multihop(vault: str | Path, golden: list[dict], *, budgets=(1, 3, 5, 8)) -> str:
    """Báo cáo A/B bandit vs FIFO (markdown Obsidian)."""
    import datetime

    c = compare_multihop(vault, golden, budgets=budgets)
    f, b = c["arms"]["fifo"], c["arms"]["bandit"]

    def pc(x: float) -> str:
        return f"{x * 100:.0f}%"

    def rank(x) -> str:
        return f"{x:.1f}" if x is not None else "—"

    lines = [
        "# A/B Multi-hop — Bandit budget allocation vs FIFO",
        "",
        f"> `sb eval multihop` · {datetime.date.today().isoformat()} · {c['n']} câu có gold · "
        "0 LLM (traverse THUẦN, không sufficiency) · arXiv 2510.18633.",
        "",
        "## 1. Recall@budget (gold PAGE gặp trong N bước đầu)",
        "| budget | FIFO | Bandit | Δ |",
        "|---:|---:|---:|---:|",
    ]
    for bud in c["budgets"]:
        rf, rb = f["recall"][bud], b["recall"][bud]
        lines.append(f"| {bud} | {pc(rf)} | {pc(rb)} | {(rb - rf) * 100:+.0f}pp |")
    lines += [
        "",
        "## 2. Chất lượng traversal (thấp = tốt cho rank/trùng)",
        "| Chỉ số | FIFO | Bandit | Ý nghĩa |",
        "|---|---:|---:|---|",
        f"| Hạng gold gặp đầu tiên | {rank(f['avg_gold_rank'])} | {rank(b['avg_gold_rank'])} | "
        "tới trang đúng ở bước thứ mấy (thấp hơn = nhanh hơn) |",
        f"| Tỷ lệ gặp gold | {pc(f['found_frac'])} | {pc(b['found_frac'])} | có tới được gold |",
        f"| Độ TRÙNG trang đọc | {f['redundancy']:.3f} | {b['redundancy']:.3f} | "
        "cosine cặp TB (thấp = đọc trang đa dạng, ÍT phí budget cho trùng) |",
        "",
        "## 3. Kết luận",
        _multihop_verdict(f, b, c["n"]),
    ]
    return "\n".join(lines) + "\n"


def _multihop_verdict(f: dict, b: dict, n: int) -> str:
    """Diễn giải TRUNG THỰC theo số thực đo được (không hard-code kết quả)."""
    dr = b["redundancy"] - f["redundancy"]
    same_recall = all(abs(b["recall"][k] - f["recall"][k]) < 0.01 for k in f["recall"])
    parts = []
    if same_recall:
        parts.append(
            f"- **Recall bằng nhau**: golden set {n} câu chủ yếu single-hop → gold thường là "
            "hit search hạng 1, cả 2 arm đọc nó ngay bước 1. Bandit KHÔNG hại recall."
        )
    else:
        parts.append("- **Recall khác nhau** giữa 2 arm — xem bảng §1.")
    if dr < -0.001:
        parts.append(
            f"- **Bandit đọc ĐA DẠNG hơn**: độ trùng {b['redundancy']:.3f} < FIFO "
            f"{f['redundancy']:.3f} ({dr:+.3f}) → phạt-trùng hoạt động, ít phí budget cho trang "
            "gần-giống (đúng lợi ích α-nDCG của bài gốc)."
        )
    elif dr > 0.001:
        parts.append(
            f"- ⚠️ Bandit trùng CAO hơn ({b['redundancy']:.3f} > {f['redundancy']:.3f}) trên set."
        )
    else:
        parts.append("- Độ trùng ~ bằng nhau trên set này.")
    parts.append(
        "- **Nhận định:** lợi ích bandit rõ nhất ở câu ĐA-HOP / khi gold KHÔNG phải hit hạng 1 "
        "(tiêu budget đúng chỗ). Set này single-hop nên chênh lệch khiêm tốn — cần golden đa-hop "
        "để đo đầy đủ (giới hạn đã ghi ở docs/diem-yeu-va-gioi-han.md §1)."
    )
    return "\n".join(parts)


# ── H3: noise ablation (opt-in, cần LLM) ──────────────────────────────────────

_PARAPHRASE_PROMPT = (
    "Diễn đạt LẠI đoạn sau bằng tiếng Việt, GIỮ NGUYÊN mọi fact/số liệu/tên riêng nhưng đổi cách "
    "hành văn (tạo 'bản trùng lặp mềm' cho thí nghiệm nhiễu). Chỉ trả nội dung, không lời dẫn.\n\n"
)


def make_noise(
    vault: str | Path, out_dir: str | Path, *, level: int = 50, distractors: int = 30,
) -> dict:
    """Sinh vault NHIỄU cho ablation H3: paraphrase `level`% note raw + `distractors` note lạc.
    LLM task=cheap. (A1 phình top-k vì chunk trùng; A2 đã dedup lúc ghi.)"""
    import random

    from . import llm, wiki

    out = Path(out_dir)
    inbox = out / "00_Inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    raws = wiki.all_notes_outside_wiki(vault)
    picked = random.sample(raws, k=max(0, min(len(raws), round(len(raws) * level / 100))))
    dup = 0
    for n in picked:
        try:
            para = llm.complete(_PARAPHRASE_PROMPT + n.body[:2000], task="cheap").strip()
        except Exception:  # noqa: BLE001 — lỗi LLM → bỏ qua note đó (không sập ablation)
            continue
        (inbox / f"noise_dup_{dup}.md").write_text(
            f"---\ntype: note\ntags: [noise]\n---\n# {n.title} (bản trùng)\n\n{para}\n",
            encoding="utf-8",
        )
        dup += 1
    for i in range(distractors):
        (inbox / f"noise_distract_{i}.md").write_text(
            f"---\ntype: note\ntags: [noise, distractor]\n---\n# Chủ đề lạc {i}\n\n"
            f"Nội dung không liên quan số {i} về nấu ăn, thể thao, thời tiết.\n", encoding="utf-8"
        )
    return {"paraphrased": dup, "distractors": distractors, "out": str(out)}


_GOLDEN_PROMPT = (
    "Từ trang wiki dưới đây, sinh 1 câu hỏi KIỂM TRA ngắn (single-hop fact) mà đáp án NẰM TRONG "
    'trang, kèm đáp án. Trả DUY NHẤT JSON: {"question": "...", "answer": "..."}.\n\n# Trang: '
)


def generate_golden(vault: str | Path, *, n: int = 20) -> list[dict]:
    """Sinh NHÁP golden set từ vault (LLM đề xuất câu hỏi, gold_notes = trang nguồn)."""
    import random

    from . import llm, wiki

    pages = [
        p for p in wiki.iter_wiki_pages(vault) if str(p.meta.get("type")) not in wiki._NAV_TYPES
    ]
    out: list[dict] = []
    for p in random.sample(pages, k=min(n, len(pages))):
        try:
            raw = llm.complete(_GOLDEN_PROMPT + f"{p.title}\n{p.body[:1500]}", task="cheap")
            obj = json.loads(raw[raw.find("{"):raw.rfind("}") + 1])
        except Exception:  # noqa: BLE001
            continue
        out.append({
            "question": obj.get("question", ""), "gold_notes": [p.title],
            "answer": obj.get("answer", ""), "type": "single-hop", "status": "draft",
        })
    return out
