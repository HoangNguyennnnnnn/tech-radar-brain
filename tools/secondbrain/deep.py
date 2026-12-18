"""Đọc SÂU nhiều note thô (kiểu RLM-lite) cho câu hỏi phải GOM từ rất nhiều tin.

'3 tháng qua có bao nhiêu tin về agent ontology, công ty nào, số liệu gì' — top-k của `wiki query`
chỉ lấy vài trang nên sót và không đếm được. Recursive Language Models (Zhang, Kraska, Khattab):
dữ liệu dài nằm NGOÀI ngữ cảnh, code lọc/cắt/đếm, model chỉ đọc lát đã chọn — trên bài gom dày đặc
OOLONG-Pairs F1 0,1 (đọc hết một lượt) → 43,9 (chỉ code) → 58,0 (thêm một tầng gọi con); hai tầng
gọi con lại tệ hơn một tầng (lỗi lan) → ở đây đúng MỘT tầng.

Các bước:
1. CODE lọc (0 LLM): chỉ mục thô SQLite (`rawindex`, BM25-lite trên chuỗi con) + ngày trong tên
   file + bỏ note nhạy cảm (không gửi cloud).
2. Model rẻ (`task="cheap"`) đọc theo LÔ ~15 note (mỗi note cắt ~800 ký tự), trả JSON cố định;
   trần số lần gọi (mặc định 8) — vượt trần thì báo độ phủ thật ('đã đọc 120/340 note khớp').
3. CODE gộp + đếm (theo tháng, theo thực thể), giữ nguồn từng sự kiện.
4. Kiểm chéo bằng đường thứ hai: số note khớp từ khoá (code) so với số model xác nhận liên quan.
Không có LLM / lỗi → vẫn trả kết quả chỉ-code (bước 1 + đếm theo tháng).
"""

from __future__ import annotations

import datetime as _dt
import math
import re
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

MAX_CALLS = 8
BATCH_CHARS = 12_000
NOTE_CHARS = 800
_DATE = re.compile(r"^(\d{4}-\d{2}-\d{2})_")
_QUOTED = re.compile(r"[\"“”']([^\"“”']{2,60})[\"“”']")

EXTRACT_PROMPT = (
    "Bạn đọc các ghi chú dưới đây để giúp trả lời câu hỏi: \"{question}\".\n"
    "Với MỖI ghi chú (theo số [i]) trả về MỘT phần tử JSON, cả danh sách là một mảng:\n"
    '[{{"i": số, "relevant": true|false, "facts": ["sự kiện/kết quả liên quan, ≤2 câu, giữ '
    'nguyên số liệu"], "entities": ["tên công ty/sản phẩm/mô hình/người"]}}]\n'
    "Chỉ dựa vào nội dung ghi chú. Không liên quan → relevant=false, facts và entities rỗng.\n\n"
    "{notes}"
)
ANSWER_PROMPT = (
    "Câu hỏi: \"{question}\"\n\nDữ liệu đã gộp bằng code (SỐ ĐẾM là chính xác — đừng tự đếm "
    "lại; độ phủ nói rõ đã đọc bao nhiêu note):\n{summary}\n\nViết câu trả lời ngắn gọn bằng tiếng "
    "Việt: trả lời thẳng câu hỏi, nêu số đếm và độ phủ, liệt kê sự kiện chính kèm [[nguồn]] như "
    "trong dữ liệu. Không thêm điều dữ liệu không có."
)


@dataclass
class RawNote:
    path: Path
    title: str
    date: str
    score: float
    text: str = ""
    record: dict = field(default_factory=dict)

    @property
    def stem(self) -> str:
        return self.path.stem


def _terms(question: str, terms: list[str] | None) -> tuple[list[str], bool]:
    """(từ khoá, bắt buộc có ĐỦ). Người dùng tự đưa → phải có đủ; tự rút từ câu hỏi → xếp IDF."""
    if terms:
        return [t.strip().lower() for t in terms if t.strip()], True
    from .wiki.text import _STOP, _tok

    quoted = [q.strip().lower() for q in _QUOTED.findall(question)]
    rest = _QUOTED.sub(" ", question)
    toks = [t for t in _tok(rest) if t not in _STOP and len(t) >= 2]
    return list(dict.fromkeys(quoted + toks)), False


def select(vault: str | Path, question: str, *, terms: list[str] | None = None,
           since: str = "", until: str = "", min_ratio: float = 0.5) -> dict:
    """Bước 1 (0 LLM): note thô khớp câu hỏi trong khoảng ngày, bỏ note nhạy cảm."""
    from .wiki import rawindex

    words, require_all = _terms(question, terms)
    if not words:
        return {"terms": [], "notes": [], "sensitive_skipped": 0}
    scores, idf = rawindex.raw_term_scores(vault, set(words))
    entries = {e.path: e for e in rawindex.raw_entries(vault)}
    if require_all:
        hits = rawindex.raw_term_hits(vault, set(words))
        need = len(set(words))
        scores = {p: s for p, s in scores.items() if hits.get(p, 0) >= need}
    elif scores:
        top = max(scores.values())
        scores = {p: s for p, s in scores.items() if s >= min_ratio * top}
    out, sensitive = [], 0
    for path, sc in scores.items():
        e = entries.get(path)
        m = _DATE.match(path.name)
        date = m.group(1) if m else ""
        if (since and (not date or date < since)) or (until and (not date or date > until)):
            continue
        if e is not None and e.sensitive:
            sensitive += 1
            continue
        out.append(RawNote(path, e.title if e else path.stem, date, round(sc, 3)))
    out.sort(key=lambda n: (-n.score, n.date, n.stem))
    return {"terms": words, "require_all": require_all, "idf": idf, "notes": out,
            "sensitive_skipped": sensitive}


def _excerpt(path: Path, limit: int = NOTE_CHARS) -> str:
    from .vault_io import load_note

    note = load_note(path)
    body = re.sub(r"\s+", " ", note.body).strip()
    return body[:limit]


def batches(notes: list[RawNote], *, budget: int = BATCH_CHARS,
            max_calls: int = MAX_CALLS) -> list[list[RawNote]]:
    """Chia lô theo ngân sách ký tự, dừng ở trần số lần gọi (phần còn lại = chưa đọc)."""
    out: list[list[RawNote]] = []
    cur: list[RawNote] = []
    size = 0
    for n in notes:
        if not n.text:
            n.text = _excerpt(n.path)
        piece = len(n.text) + len(n.title) + 40
        if cur and size + piece > budget:
            out.append(cur)
            if len(out) >= max_calls:
                return out
            cur, size = [], 0
        cur.append(n)
        size += piece
    if cur and len(out) < max_calls:
        out.append(cur)
    return out


def _render_batch(batch: list[RawNote]) -> str:
    return "\n\n".join(f"[{k}] ({n.date or 'không rõ ngày'}) {n.title}\n{n.text}"
                       for k, n in enumerate(batch, 1))


def aggregate(read: list[RawNote], matched: list[RawNote]) -> dict:
    """Bước 3 (code): đếm theo tháng (mọi note khớp + note model xác nhận), thực thể, sự kiện."""
    rel = [n for n in read if n.record.get("relevant")]
    ents: Counter = Counter()
    shown: dict[str, str] = {}
    for n in rel:
        for e in {str(x).strip() for x in n.record.get("entities") or [] if str(x).strip()}:
            ents[e.lower()] += 1
            shown.setdefault(e.lower(), e)
    facts = [{"fact": str(f).strip(), "source": n.stem, "date": n.date}
             for n in rel for f in (n.record.get("facts") or []) if str(f).strip()]
    return {
        "matched_by_month": dict(sorted(Counter(n.date[:7] or "?" for n in matched).items())),
        "relevant_by_month": dict(sorted(Counter(n.date[:7] or "?" for n in rel).items())),
        "entities": [{"name": shown[k], "notes": c} for k, c in ents.most_common(20)],
        "facts": facts,
        "relevant": len(rel),
    }


def deep_query(
    vault: str | Path, question: str, *, terms: list[str] | None = None, since: str = "",
    until: str = "", max_calls: int = MAX_CALLS, use_llm: bool = True, answer: bool = True,
    complete: Callable[..., str] | None = None,
) -> dict:
    """Trả lời câu hỏi kiểu GOM/ĐẾM trên note thô. Kết quả luôn kèm độ phủ + kiểm chéo."""
    sel = select(vault, question, terms=terms, since=since, until=until)
    matched: list[RawNote] = sel["notes"]
    res: dict = {
        "question": question, "terms": sel["terms"], "since": since, "until": until,
        "coverage": {"matched": len(matched), "read": 0, "calls": 0,
                     "sensitive_skipped": sel["sensitive_skipped"]},
        "code_only": {"matched_by_month": dict(sorted(
            Counter(n.date[:7] or "?" for n in matched).items())),
            "top": [{"title": n.title, "source": n.stem, "date": n.date} for n in matched[:15]]},
        "mode": "code",
    }
    if not use_llm or not matched:
        return res
    from . import llm

    complete = complete or llm.complete
    read: list[RawNote] = []
    errors = 0
    for batch in batches(matched, max_calls=max_calls):
        res["coverage"]["calls"] += 1
        try:
            out = llm.parse_json(complete(EXTRACT_PROMPT.format(
                question=question, notes=_render_batch(batch)), task="cheap"), want=list)
        except Exception:  # noqa: BLE001 — một lô lỗi không làm hỏng cả lượt
            out = None
        if not isinstance(out, list):
            errors += 1
            continue
        by_i = {int(r.get("i")): r for r in out
                if isinstance(r, dict) and str(r.get("i", "")).isdigit()}
        for k, n in enumerate(batch, 1):
            n.record = by_i.get(k, {})
            read.append(n)
    if not read:
        res["coverage"]["llm_errors"] = errors
        return res
    agg = aggregate(read, matched)
    precision = agg["relevant"] / len(read)
    res.update({
        "mode": "llm",
        "result": agg,
        "check": {   # đường thứ hai: khớp từ khoá (code) ↔ model xác nhận liên quan
            "keyword_matched": len(matched), "read": len(read),
            "model_relevant": agg["relevant"], "precision_of_filter": round(precision, 3),
            "estimated_relevant_total": math.floor(precision * len(matched) + 0.5),
        },
    })
    res["coverage"].update({"read": len(read), "llm_errors": errors})
    if answer and agg["relevant"]:
        try:
            res["answer"] = complete(ANSWER_PROMPT.format(
                question=question, summary=summarize(res)), task="cheap").strip()
            res["coverage"]["calls"] += 1
        except Exception:  # noqa: BLE001
            pass
    return res


def summarize(res: dict, max_facts: int = 40) -> str:
    """Bản gộp dạng chữ (cho bước viết câu trả lời / in CLI)."""
    cov = res["coverage"]
    lines = [f"Độ phủ: khớp từ khoá {cov['matched']} note · đã đọc {cov['read']} · "
             f"bỏ {cov['sensitive_skipped']} note nhạy cảm · {cov['calls']} lần gọi model."]
    r = res.get("result")
    if not r:
        lines.append("Theo tháng (khớp từ khoá): " + ", ".join(
            f"{k}: {v}" for k, v in res["code_only"]["matched_by_month"].items()))
        return "\n".join(lines)
    chk = res["check"]
    lines.append(f"Model xác nhận liên quan: {chk['model_relevant']}/{chk['read']} note đã đọc "
                 f"(ước tổng ≈ {chk['estimated_relevant_total']} trên {chk['keyword_matched']} "
                 "note khớp).")
    lines.append("Theo tháng (liên quan): " + ", ".join(
        f"{k}: {v}" for k, v in r["relevant_by_month"].items()))
    if r["entities"]:
        lines.append("Thực thể nhắc nhiều: " + ", ".join(
            f"{e['name']} ({e['notes']})" for e in r["entities"][:12]))
    lines += [f"- ({f['date']}) {f['fact']} [[{f['source']}]]" for f in r["facts"][:max_facts]]
    return "\n".join(lines)


def parse_day(text: str) -> str:
    """'2026-09-01' | '90d' (90 ngày trước) | '' → YYYY-MM-DD hoặc ''."""
    text = (text or "").strip()
    if not text:
        return ""
    m = re.fullmatch(r"(\d+)\s*d", text)
    if m:
        return (_dt.date.today() - _dt.timedelta(days=int(m.group(1)))).isoformat()
    return _dt.date.fromisoformat(text).isoformat()
