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
