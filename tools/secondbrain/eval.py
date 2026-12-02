"""Eval harness (0 LLM ở lõi) — đo lớp truy hồi của compiled-wiki trên GOLDEN SET.

- `retrieval_report`: recall@k của ĐƯỜNG PRODUCTION (`query_context` — answer/MCP/web dùng).
- `report_multihop`: A/B bandit vs FIFO cho traverse đa-hop (arXiv 2510.18633).
- `report_bench`: benchmark công khai (HotpotQA / XQuAD-vi / JSQuAD-ja) — ablation retrieval.
- `generate_golden`: LLM đề xuất NHÁP golden set (người duyệt rồi mới dùng).
Chấm CÂU TRẢ LỜI (LLM-as-judge) ở `ragas_eval.py`. Đường đọc có ghi (log.md, refine) → eval
chạy trên bản sao vault (`vault_snapshot`), không bao giờ đụng vault thật.

Golden set JSONL: {"question": "...", "gold_notes": ["Tên trang", ...], "type": "single-hop"}.
"""

from __future__ import annotations

import json
import re
import shutil
import tempfile
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

# BM25 CHUNG với production (wiki.search) → số bench luôn đo đúng công thức đang chạy.
from .wiki.text import _bm25_prep, _bm25_scores, _tok

KS = (1, 3, 5, 8)


@contextmanager
def vault_snapshot(vault: str | Path) -> Iterator[Path]:
    """Bản sao tạm của vault cho eval — `query_context` ghi log.md, `answer` refine ghi trang."""
    tmp = Path(tempfile.mkdtemp(prefix="sb-eval-"))
    try:
        shutil.copytree(vault, tmp / "vault")
        yield tmp / "vault"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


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


def load_golden(path: str | Path) -> list[dict]:
    """Đọc golden set JSONL (bỏ dòng trống/comment '#' và câu đã duyệt là `status: invalid` —
    giữ trong file để biết vì sao loại, không tính vào số đo)."""
    p = Path(path)
    if not p.exists():
        return []
    out = []
    for ln in p.read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln and not ln.startswith("#"):
            row = json.loads(ln)
            if row.get("status") != "invalid":
                out.append(row)
    return out


def retrieval_scores(vault: str | Path, golden: list[dict], ks: tuple[int, ...] = KS) -> dict:
    """recall@k trang-gold theo `query_context` (đường production), 1 lần truy hồi k=max/câu."""
    from . import wiki

    rows = []
    for g in golden:
        if not g.get("gold_notes"):
            continue                                  # abstention: không có trang đúng để đo
        pages = wiki.query_context(vault, g["question"], k=max(ks))["pages"]
        titles = [p["title"] for p in pages]
        rows.append({"question": g["question"], "type": g.get("type", "?"),
                     "recall": {k: recall_at_k(titles[:k], g["gold_notes"]) for k in ks},
                     # hit@k = trúng ÍT NHẤT 1 trang gold (dùng cho probe-từ-nguồn: tìm ra ĐƯỢC
                     # trang biên dịch từ nguồn là đủ, không đòi đủ mọi trang cùng nguồn)
                     "hit": {k: 1.0 if recall_at_k(titles[:k], g["gold_notes"]) > 0 else 0.0
                             for k in ks},
                     "top": titles[:3]})
    return {"n": len(rows), "ks": ks, "rows": rows}


def retrieval_report(vault: str | Path, golden: list[dict], ks: tuple[int, ...] = KS) -> str:
    """Báo cáo markdown recall@k (chạy trên bản sao vault)."""
    import datetime

    with vault_snapshot(vault) as snap:
        s = retrieval_scores(snap, golden, ks)
    rows = s["rows"]

    def mean(k: int, sel: list[dict]) -> str:
        return f"{sum(r['recall'][k] for r in sel) / len(sel):.1%}" if sel else "—"

    types = sorted({r["type"] for r in rows})
    out = [
        "# Recall@k — đường truy hồi production (`query_context`)", "",
        f"> `sb eval qa` · {datetime.date.today().isoformat()} · {s['n']} câu có trang-gold "
        "· 0 LLM", "",
        "| k | Tất cả | " + " | ".join(types) + " |",
        "|---" * (len(types) + 2) + "|",
        *(f"| {k} | {mean(k, rows)} | " + " | ".join(mean(k, [r for r in rows if r["type"] == t])
                                                     for t in types) + " |" for k in ks),
        "", "## Câu hụt trang-gold ở k=5", "",
    ]
    miss = [r for r in rows if r["recall"][5] < 1] if 5 in ks else []
    out += [f"- {r['question']} → top-3: {', '.join(r['top'])}" for r in miss] or ["- (không có)"]
    return "\n".join(out) + "\n"


# ── A/B multi-hop: Bandit budget allocation vs FIFO (arXiv 2510.18633) ─────────
# Đo THUẦN retrieval (0 LLM, không sufficiency): traverse tới hết budget, so recall@budget của
# gold PAGE + hạng gặp gold đầu tiên + độ TRÙNG trang đọc (diversity). Chứng minh bandit tiêu
# budget khôn hơn FIFO. Lưu ý: golden đa số single-hop → recall dễ bằng nhau; diversity mới khác.


_SENT_SPLIT = re.compile(r"(?<=[.!?])\s+|\n")
# Dòng MỤC THAM KHẢO / danh sách tác giả — là chữ của paper nhưng KHÔNG phải nội dung để hỏi.
_REF_LINE = re.compile(r"et al\.|Conference|Proceedings|Journal|Transactions|arXiv|vol\.|pp\.|"
                       r"doi|ISBN|University Press", re.I)
# Dòng MÃ / JSON / bảng dữ liệu — chữ trong nguồn nhưng không ai hỏi bằng câu đó.
_CODEY = re.compile(r"[{}<>]|\"\s*:\s*\"|\bdef \b|\bfunction\b|\bimport \b|\breturn\b|\|\s*-{3,}")


def raw_probes(vault: str | Path, *, n: int = 40, seed: int = 0) -> list[dict]:
    """Sinh câu hỏi từ CHỮ CỦA NGUỒN (0 LLM) — chống thiên vị 'self-test' của golden hiện tại.

    Golden cũ hỏi trang bằng CHÍNH chữ của trang (LLM sinh câu hỏi TỪ trang) nên recall luôn đẹp
    (docs/diem-yeu-va-gioi-han §1 tự nhận). Ở đây: lấy 1 câu ĐẶC TRƯNG trong note thô, gold = mọi
    trang có `sources` trỏ note đó → đo đúng tình huống thật "nhớ mang máng chữ trong paper, hỏi
    xem bộ não có gì". Bỏ câu trích dẫn/URL/heading; ưu tiên câu dài, nhiều từ nội dung.
    """
    import random

    from . import wiki
    from .facts import _metric_nums
    from .wiki.ledger import cite_slug

    pages = list(wiki.iter_wiki_pages(vault))
    by_slug: dict[str, list[str]] = {}
    for p in pages:
        for s in p.meta.get("sources") or []:
            by_slug.setdefault(cite_slug(str(s)), []).append(p.title)
    out: list[dict] = []
    for raw in wiki.all_notes_outside_wiki(vault):
        gold = by_slug.get(raw.title)
        if not gold:
            continue
        cands = [" ".join(s.split()) for s in _SENT_SPLIT.split(raw.body)]
        cands = [s for s in cands
                 if 60 <= len(s) <= 260 and not s.startswith(("#", ">", "-", "|", "["))
                 and "http" not in s and not _REF_LINE.search(s) and not _CODEY.search(s)
                 and len(_metric_nums(s)) < 6 and len(_tok(s)) >= 6]
        if not cands:
            continue
        cands.sort(key=len, reverse=True)
        out.append({"question": cands[len(cands) // 2], "gold_notes": gold,
                    "type": "raw-probe", "source": raw.title})
    # Hai note thô TRÙNG nội dung (cùng bài capture 2 lần) sinh ra CÙNG một câu hỏi → câu đó bị
    # tính 2 lần, làm lệch tỷ lệ. Gộp: giữ 1 câu, hợp nhất gold của mọi nguồn sinh ra nó.
    uniq: dict[str, dict] = {}
    for pr in out:
        if (cur := uniq.get(pr["question"])) is None:
            uniq[pr["question"]] = pr
        else:
            cur["gold_notes"] = sorted({*cur["gold_notes"], *pr["gold_notes"]})
            cur["source"] = f"{cur['source']} +{pr['source']}"
    out = list(uniq.values())
    random.Random(seed).shuffle(out)
    return out[:n]


def blur_probe(question: str, *, seed: int = 0, keep: float = 0.65) -> str:
    """Biến câu NGUYÊN VĂN thành câu 'nhớ mang máng': giữ ~`keep` số từ, đúng thứ tự.

    Cần thiết để thước đo KHÔNG tự giải bài của mình: truy hồi có thưởng TRÍCH NGUYÊN VĂN
    (`_source_bonus`), mà probe lại cắt nguyên si từ nguồn → hỏi nguyên văn thì gần như luôn trúng,
    không nói lên gì về câu hỏi thật. Bản mờ giữ nội dung nhưng phá thế 'khớp chuỗi'.
    """
    import random

    words = question.split()
    kept = words
    for rate in (keep, 0.8, 0.9):       # câu ít từ nội dung → nới tay, ĐỪNG trả lại câu nguyên văn
        rnd = random.Random(f"{seed}:{question}")
        cand = [w for w in words if rnd.random() < rate]
        if len(_tok(" ".join(cand))) >= 6:
            kept = cand
            break
    if " ".join(kept) in question and len(kept) > 2:
        kept.pop(len(kept) // 2)        # chỉ bỏ ở ĐẦU/CUỐI ⇒ vẫn là chuỗi con → bỏ thêm 1 từ GIỮA
    return " ".join(kept)


def raw_probe_report(vault: str | Path, *, n: int = 40, ks: tuple[int, ...] = KS) -> str:
    """Báo cáo recall khi hỏi bằng chữ của NGUỒN (bổ trợ `sb eval qa`, 0 LLM)."""
    import datetime

    probes = raw_probes(vault, n=n)
    if not probes:
        return "# Recall — câu hỏi từ NGUỒN\n\n(không có note thô nào được trang wiki trích)\n"
    blurred = [{**p, "question": blur_probe(p["question"])} for p in probes]
    with vault_snapshot(vault) as snap:
        s = retrieval_scores(snap, probes, ks)
        sb = retrieval_scores(snap, blurred, ks)
    rows, rows_b = s["rows"], sb["rows"]

    def mean(rs: list[dict], k: int, key: str = "hit") -> str:
        return f"{sum(r[key][k] for r in rs) / len(rs):.1%}"

    gold_of = {p["question"]: p["gold_notes"] for p in blurred}
    miss = sorted((r for r in rows_b if r["hit"][5] < 1), key=lambda r: r["hit"][5])
    return "\n".join([
        "# Recall@k — câu hỏi lấy từ CHỮ CỦA NGUỒN (chống thiên vị self-test)", "",
        f"> `sb eval raw` · {datetime.date.today().isoformat()} · {s['n']} câu · 0 LLM. Gold ="
        " trang có `sources` trỏ note thô đó. Khác `eval qa`: câu hỏi KHÔNG sinh từ trang wiki,"
        " nên đo được 'nhớ chữ trong paper → tìm ra trang đã biên dịch'.", "",
        "> **Hai chế độ hỏi.** *Nguyên văn* = dán y hệt câu trong nguồn (truy hồi có thưởng"
        " trích-nguyên-văn nên gần như luôn trúng — chính vì thế con số này KHÔNG dùng để khoe"
        " chất lượng chung). *Nhớ mang máng* = bỏ bớt ~35% số từ, giữ thứ tự → phá thế khớp chuỗi,"
        " đây mới là số đo ca khó.", "",
        "| k | " + " | ".join(str(k) for k in ks) + " |",
        "|---" * (len(ks) + 1) + "|",
        "| hit — hỏi NGUYÊN VĂN | " + " | ".join(mean(rows, k) for k in ks) + " |",
        "| **hit — nhớ MANG MÁNG** | " + " | ".join(mean(rows_b, k) for k in ks) + " |",
        "| recall (đủ mọi trang cùng nguồn) — mang máng | "
        + " | ".join(mean(rows_b, k, "recall") for k in ks) + " |", "",
        f"## {len(miss)} câu hụt ở k=5 (chế độ nhớ mang máng)", "",
        *(f"- `{r['question'][:110]}…` → gold {gold_of.get(r['question'], [])[:2]}"
          f" · top {r['top'][:2]}" for r in miss[:15]),
    ]) + "\n"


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


_GOLDEN_PROMPT = (
    "Từ trang wiki dưới đây, sinh 1 câu hỏi KIỂM TRA ngắn (single-hop fact) mà đáp án NẰM TRONG "
    'trang, kèm đáp án. Trả DUY NHẤT JSON: {"question": "...", "answer": "..."}.\n\n# Trang: '
)


_GOLDEN_RAW_PROMPT = (
    "Từ ĐOẠN NGUỒN dưới đây, sinh 1 câu hỏi kiểm tra BẰNG TIẾNG VIỆT về MỘT fact cụ thể (tên, số "
    "liệu, quan hệ, kết luận) mà đáp án NẰM TRONG đoạn, kèm đáp án ngắn. KHÔNG chép nguyên câu của "
    "đoạn làm câu hỏi; bỏ qua mục lục, trích dẫn, tên tác giả. Trả DUY NHẤT JSON: "
    '{"question": "...", "answer": "..."}.\n\n# Nguồn: '
)


def _raw_window(body: str, rng, width: int = 2000) -> str:
    """Một cửa sổ ngẫu nhiên trong thân nguồn (không chỉ phần đầu — abstract dễ đoán nhất)."""
    body = body.strip()
    if len(body) <= width:
        return body
    start = rng.randrange(0, len(body) - width)
    nl = body.find("\n", start)
    start = nl + 1 if 0 <= nl < start + width // 2 else start
    return body[start:start + width]


def generate_golden(
    vault: str | Path, *, n: int = 20, from_raw: bool = False, seed: int | None = None,
) -> list[dict]:
    """Sinh NHÁP golden set (LLM đề xuất câu hỏi + đáp án; người CHỐT rồi mới tính số).

    `from_raw=False`: hỏi từ CHỮ TRANG WIKI (gold_notes = trang đó) — nhanh nhưng THIÊN VỊ wiki:
    đo `sb eval longctx` 2026-12-02, câu sinh kiểu này luôn trả lời được từ wiki kể cả khi trang
    chứa ý ngoài nguồn. `from_raw=True`: hỏi từ một đoạn NGẪU NHIÊN của NGUỒN THÔ, gold_notes = các
    trang wiki trích nguồn đó → đo đúng "wiki có giữ được điều nguồn nói không". Note nhạy cảm và
    nguồn chưa trang nào trích bị bỏ.
    """
    import random

    from . import llm, wiki

    rng = random.Random(seed)
    if from_raw:
        return _golden_from_raw(vault, n, rng)
    pages = [
        p for p in wiki.iter_wiki_pages(vault) if str(p.meta.get("type")) not in wiki._NAV_TYPES
    ]
    out: list[dict] = []
    for p in rng.sample(pages, k=min(n, len(pages))):
        try:
            raw = llm.complete(_GOLDEN_PROMPT + f"{p.title}\n{p.body[:1500]}", task="cheap")
        except Exception:  # noqa: BLE001
            continue
        obj = llm.parse_json(raw, dict)
        if not obj:
            continue
        out.append({
            "question": obj.get("question", ""), "gold_notes": [p.title],
            "answer": obj.get("answer", ""), "type": "single-hop", "status": "draft",
        })
    return out


def _golden_from_raw(vault: str | Path, n: int, rng) -> list[dict]:
    from . import llm, wiki
    from .vault_io import load_note
    from .wiki.ledger import _resolve_source_cite

    citing: dict[str, list[str]] = {}               # đường dẫn note thô → trang wiki trích nó
    for p in wiki.iter_wiki_pages(vault):
        if not wiki._is_active(p) or wiki.is_sensitive_note(p):
            continue
        for s in p.meta.get("sources") or []:
            rp = _resolve_source_cite(vault, str(s))
            if rp is not None and "_Wiki" not in rp.parts:
                citing.setdefault(str(rp), []).append(p.title)
    raws = []
    for path in sorted(citing):
        try:
            note = load_note(path)
        except (OSError, ValueError):
            continue
        if not wiki.is_sensitive_note(note) and len(note.body.strip()) >= 300:
            raws.append(note)
    out: list[dict] = []
    for note in rng.sample(raws, k=min(n, len(raws))):
        try:
            raw = llm.complete(
                _GOLDEN_RAW_PROMPT + f"{note.title}\n{_raw_window(note.body, rng)}", task="cheap")
        except Exception:  # noqa: BLE001
            continue
        obj = llm.parse_json(raw, dict)
        if not obj or not obj.get("question") or not obj.get("answer"):
            continue
        out.append({
            "question": obj["question"], "gold_notes": citing[str(note.path)][:3],
            "answer": obj["answer"], "type": "single-hop", "status": "draft",
            "origin": "raw", "source": note.path.stem,
        })
    return out


# ── Benchmark CÔNG KHAI (HotpotQA EN đa-hop + XQuAD tiếng Việt) — 0 LLM ────────
# "Test lớn hơn, cụ thể hơn": đo stack retrieval trên bộ dữ liệu THẬT nghìn-doc
# thay vì golden set 5 câu, kèm ABLATION 5 arm để trả lời "cải tiến được không?".

_DS_API = ("https://datasets-server.huggingface.co/rows?dataset={ds}"
           "&config={cfg}&split={split}&offset={off}&limit={lim}")


def _fetch_rows(ds: str, cfg: str, split: str, n: int) -> list[dict]:
    """Tải n rows qua HF datasets-server (phân trang ≤100/call), cache đĩa .bench_wiki/."""
    import urllib.parse
    import urllib.request

    cache = Path(".bench_wiki")
    cache.mkdir(exist_ok=True)
    fp = cache / f"rows_{ds.replace('/', '-')}_{cfg}_{split}_{n}.json"
    if fp.exists():
        return json.loads(fp.read_text(encoding="utf-8"))
    rows: list[dict] = []
    off = 0
    while len(rows) < n:
        lim = min(100, n - len(rows))
        url = _DS_API.format(
            ds=urllib.parse.quote(ds, safe=""), cfg=cfg, split=split, off=off, lim=lim,
        )
        req = urllib.request.Request(url, headers={"User-Agent": "SB-bench/1.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            batch = json.loads(r.read().decode("utf-8")).get("rows", [])
        if not batch:
            break
        rows += [b["row"] for b in batch]
        off += lim
    fp.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
    return rows


def _load_hotpot(n: int):
    """HotpotQA distractor (EN, ĐA-HOP thật): gold = 2 đoạn supporting/câu; corpus gộp
    toàn bộ đoạn (supporting + distractor) của n câu → pool nghìn-doc khó thật."""
    rows = _fetch_rows("hotpotqa/hotpot_qa", "distractor", "validation", n)
    corpus: dict[str, tuple[str, str]] = {}
    queries: list[str] = []
    golds: list[list[str]] = []
    for row in rows:
        queries.append(row["question"])
        golds.append(list(dict.fromkeys(row["supporting_facts"]["title"])))
        for title, sents in zip(
            row["context"]["title"], row["context"]["sentences"], strict=False,
        ):
            corpus.setdefault(title, (title, " ".join(sents)))
    return queries, golds, corpus


def _load_xquad_vi(n: int):
    """XQuAD tiếng Việt (fallback MLQA vi.vi): gold = đoạn văn chứa đáp án."""
    import hashlib

    try:
        rows = _fetch_rows("google/xquad", "xquad.vi", "validation", n)
    except Exception:  # noqa: BLE001 — datasets-server thiếu config → fallback
        rows = _fetch_rows("facebook/mlqa", "mlqa.vi.vi", "validation", n)
    corpus: dict[str, tuple[str, str]] = {}
    queries: list[str] = []
    golds: list[list[str]] = []
    for row in rows:
        ctx = row["context"].strip()
        cid = hashlib.sha1(ctx.encode("utf-8")).hexdigest()[:12]
        corpus.setdefault(cid, (" ".join(ctx.split()[:8]), ctx))
        queries.append(row["question"])
        golds.append([cid])
    return queries, golds, corpus


def _load_jsquad_ja(n: int):
    """JSQuAD tiếng Nhật (JGLUE, mirror sbintuitions — TyDiQA-GoldP KHÔNG có ja):
    gold = đoạn Wikipedia chứa đáp án (dedup hash như XQuAD). Bỏ câu is_impossible;
    title lấy từ row vì context JA không có dấu cách để cắt 8-từ."""
    import hashlib

    rows = [
        r for r in _fetch_rows("sbintuitions/JSQuAD", "default", "validation", n * 2)
        if not r.get("is_impossible")
    ][:n]
    corpus: dict[str, tuple[str, str]] = {}
    queries: list[str] = []
    golds: list[list[str]] = []
    for row in rows:
        ctx = row["context"].strip()
        cid = hashlib.sha1(ctx.encode("utf-8")).hexdigest()[:12]
        corpus.setdefault(cid, (str(row.get("title", "")).strip(), ctx))
        queries.append(row["question"])
        golds.append([cid])
    return queries, golds, corpus


# key CLI --sets → (nhãn báo cáo, loader). Thứ tự = thứ tự xuất hiện trong báo cáo.
_BENCH_SETS = {
    "hotpot": ("HotpotQA (EN, đa-hop)", _load_hotpot),
    "xquad-vi": ("XQuAD-vi (Tiếng Việt)", _load_xquad_vi),
    "jsquad-ja": ("JSQuAD-ja (Tiếng Nhật)", _load_jsquad_ja),
}


def _rank_of(scores: list[float]) -> dict[int, int]:
    """doc_idx → hạng (0 = tốt nhất)."""
    order = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
    return {i: r for r, i in enumerate(order)}


def bench_public(*, n: int = 200, k: int = 5, sets: str = "") -> dict:
    """Chạy 5 arm retrieval trên benchmark công khai → metric cụ thể từng arm.

    Arms: dense (cosine) · bm25 · hybrid-prod (0.5/0.5 min-max + 0.2 title — công thức
    wiki.search hiện hành) · rrf (fusion theo HẠNG, k=60) · rrf+title (RRF 3 danh sách).
    Metrics: hit@1 · recall@k (tỷ lệ gold trong top-k) · MRR@10. 0 LLM, tái lập được.
    `sets`: chọn bộ chạy (vd "tydiqa-ja" để A/B embedder không tốn lại cả EN+VI).
    """
    from . import embeddings, wiki
    from .wiki.retrieval import _name_bonus

    keys = [s.strip() for s in sets.split(",") if s.strip()] or list(_BENCH_SETS)
    bad = [x for x in keys if x not in _BENCH_SETS]
    if bad:
        raise ValueError(f"Bộ không biết: {bad} — chọn trong {list(_BENCH_SETS)}")
    datasets = {_BENCH_SETS[x][0]: _BENCH_SETS[x][1](n) for x in _BENCH_SETS if x in keys}
    results: dict[str, dict[str, dict[str, float]]] = {}
    meta: dict[str, dict] = {}
    for ds_name, (queries, golds, corpus) in datasets.items():
        ids = list(corpus)
        titles = [corpus[i][0] for i in ids]
        texts = [f"{corpus[i][0]} {corpus[i][1]}" for i in ids]
        docs_toks = [wiki._tok(t) for t in texts]
        title_names = [[t] for t in titles]
        import os as _os

        # Lô nhỏ chống nổ RAM (gặp THẬT 2 lần: lô 128 → numpy MemoryError; model 0.6B
        # còn nổ ONNX 'bad allocation' ở lô 16). SB_BENCH_EMBED_BATCH chỉnh theo máy/model.
        eb = max(1, int(_os.environ.get("SB_BENCH_EMBED_BATCH", "16")))
        doc_vecs: list[list[float]] = []
        for s in range(0, len(texts), eb):
            doc_vecs += embeddings.embed(texts[s:s + eb])
        q_vecs: list[list[float]] = []
        qb = max(eb * 4, 16)
        for s in range(0, len(queries), qb):
            q_vecs += embeddings.embed(queries[s:s + qb])

        # SB_BENCH_RERANK=1 → thêm arm thứ 6: hybrid rồi CE re-score cửa sổ top-20
        # (cùng cơ chế wiki.search khi bật SB_RERANKER) — đo trước khi tin reranker.
        rr_on = bool(_os.environ.get("SB_BENCH_RERANK"))
        arm_names = ["dense", "bm25", "hybrid-prod", "rrf", "rrf+title"] + (
            ["hybrid+rerank"] if rr_on else [])
        arms = {a: {"hit1": 0.0, "recall": 0.0, "mrr": 0.0} for a in arm_names}
        # Cosine numpy matmul (chuẩn hoá 1 lần) + BM25 tiền-xử-lý: trước đây 2 vòng
        # Python thuần này chiếm ~80% thời gian bench (~25 phút cho 3 bộ).
        import numpy as _np

        dmat = _np.asarray(doc_vecs, dtype=_np.float32)
        dmat /= _np.linalg.norm(dmat, axis=1, keepdims=True) + 1e-12
        qmat = _np.asarray(q_vecs, dtype=_np.float32)
        qmat /= _np.linalg.norm(qmat, axis=1, keepdims=True) + 1e-12
        prep = _bm25_prep(docs_toks)
        for qi in range(len(queries)):
            gold = set(golds[qi])
            q_terms = wiki._tok(queries[qi])
            cos = (dmat @ qmat[qi]).tolist()
            bm = _bm25_scores(docs_toks, q_terms, prep)
            tb = _name_bonus(q_terms, title_names)             # CÙNG hàm wiki.search dùng

            def _norm(xs: list[float]) -> list[float]:
                lo, hi = min(xs), max(xs)
                return [(x - lo) / (hi - lo) if hi > lo else 0.0 for x in xs]

            cn, bn = _norm(cos), _norm(bm)
            r_cos, r_bm, r_tb = _rank_of(cos), _rank_of(bm), _rank_of(tb)
            score_by_arm = {
                "dense": cos,
                "bm25": bm,
                "hybrid-prod": [0.5 * cn[i] + 0.5 * bn[i] + 0.2 * tb[i]
                                for i in range(len(ids))],
                "rrf": [1 / (60 + r_cos[i]) + 1 / (60 + r_bm[i]) for i in range(len(ids))],
                "rrf+title": [1 / (60 + r_cos[i]) + 1 / (60 + r_bm[i])
                              + (1 / (60 + r_tb[i]) if tb[i] > 0 else 0.0)
                              for i in range(len(ids))],
            }
            if rr_on:
                hy = score_by_arm["hybrid-prod"]
                top20 = sorted(range(len(ids)), key=hy.__getitem__, reverse=True)[:20]
                cen = _norm(embeddings.rerank(queries[qi], [texts[i][:1200] for i in top20]))
                sc, m = list(hy), max(hy)
                for r, i in enumerate(top20):
                    sc[i] = m + 1.0 + cen[r]      # cửa sổ top-20 chiếm đầu, xếp theo CE
                score_by_arm["hybrid+rerank"] = sc
            for arm, scores in score_by_arm.items():
                top = sorted(range(len(ids)), key=lambda i: scores[i], reverse=True)[:10]
                top_ids = [ids[i] for i in top]
                arms[arm]["hit1"] += 1.0 if top_ids[0] in gold else 0.0
                arms[arm]["recall"] += len(gold & set(top_ids[:k])) / len(gold)
                rank = next((r for r, d in enumerate(top_ids) if d in gold), None)
                arms[arm]["mrr"] += 1 / (rank + 1) if rank is not None else 0.0
        nq = len(queries)
        results[ds_name] = {a: {m: v / nq for m, v in s.items()} for a, s in arms.items()}
        meta[ds_name] = {"queries": nq, "docs": len(ids)}
    return {"results": results, "meta": meta, "k": k}


def report_bench(*, n: int = 200, k: int = 5,
                 out: str | Path = "docs/eval/bench-public.md", sets: str = "") -> str:
    import datetime

    res = bench_public(n=n, k=k, sets=sets)
    n_arms = len(next(iter(res["results"].values()))) if res["results"] else 5
    lines = [
        "# Benchmark CÔNG KHAI — stack retrieval trên dữ liệu thật (0 LLM)", "",
        f"> `sb eval bench` · {datetime.date.today()} · ablation {n_arms} arm · "
        "cùng tokenizer/BM25/embedding với prod (`wiki.search`).", "",
    ]
    for ds, arms in res["results"].items():
        m = res["meta"][ds]
        lines += [f"## {ds} — {m['queries']} câu hỏi · {m['docs']} documents", "",
                  f"| Arm | hit@1 | recall@{res['k']} | MRR@10 |", "|---|---:|---:|---:|"]
        best = max(arms, key=lambda a: arms[a]["recall"])
        for arm, s in arms.items():
            mark = " ★" if arm == best else ""
            lines.append(f"| {arm}{mark} | {s['hit1']:.1%} | {s['recall']:.1%} "
                         f"| {s['mrr']:.3f} |")
        lines.append("")
    text = "\n".join(lines)
    outp = Path(out)
    outp.parent.mkdir(parents=True, exist_ok=True)
    outp.write_text(text, encoding="utf-8")
    return text
