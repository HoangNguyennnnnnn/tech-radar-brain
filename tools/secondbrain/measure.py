"""Phase 4 — Đo lường 5 chỉ số đánh giá Second Brain.

Hàm công khai:
    run_all(vault)       → (list[Metric], n_notes)
    render_report(...)   → str  (Markdown)
    main()               → None (CLI entry point)

Mỗi metric graceful-fallback về N/A nếu Neo4j / fastembed không khả dụng.
"""

from __future__ import annotations

import re
import sys
import time
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from . import vault_io
from .config import get_settings

ROOT = Path(__file__).parent.parent.parent
REPORT_PATH = ROOT / "docs" / "measurement-report.md"


@dataclass
class Metric:
    name: str
    value: float | str   # float [0,1] cho tỷ lệ, str cho giá trị khác / "N/A"
    target: str
    passed: bool | None  # None = N/A (không đủ dữ liệu / service offline)
    detail: str = ""
    kind: str = "structural"  # "structural" (proxy, rẻ) hoặc "semantic" (LLM judge)


def _pct(v: float) -> str:
    return f"{v * 100:.1f}%"


def _related_titles(note: vault_io.Note) -> list[str]:
    """Parse [[Title]] từ trường `related` trong frontmatter."""
    return [
        m.group(1).strip()
        for item in (note.meta.get("related") or [])
        for m in [re.match(r"\[\[([^\]|#]+)", str(item))]
        if m
    ]


# ── M1: Tỷ lệ tái sử dụng kiến thức ─────────────────────────────────────────

def measure_reuse_rate(notes: list[vault_io.Note]) -> Metric:
    """% note có ≥1 wikilink nội bộ (body hoặc related) trỏ tới note khác trong vault."""
    note_titles = {n.title for n in notes}
    linked = sum(
        1 for n in notes
        if (any(w in note_titles for w in n.wikilinks)
            or any(t in note_titles for t in _related_titles(n)))
    )
    ratio = linked / len(notes) if notes else 0.0
    return Metric(
        "Tỷ lệ tái sử dụng kiến thức",
        ratio, "> 40%",
        ratio > 0.40,
        f"{linked}/{len(notes)} note có wikilink nội bộ",
    )


# ── M2: Tốc độ tìm kiếm ───────────────────────────────────────────────────────

def measure_search_speed() -> Metric:
    """Thời gian trung bình Neo4j local search (ms). N/A nếu Neo4j offline."""
    try:
        from .graph import get_session
        from .query import _local_search

        queries = ["AI Orchestration", "Knowledge Graph", "Spaced Repetition"]
        times: list[float] = []
        with get_session() as session:
            for q in queries:
                t0 = time.perf_counter()
                _local_search(q, session)
                times.append(time.perf_counter() - t0)

        avg_ms = sum(times) / len(times) * 1000
        return Metric(
            "Tốc độ tìm kiếm",
            f"{avg_ms:.0f} ms",
            "< 30 000 ms",
            avg_ms < 30_000,
            f"Avg {avg_ms:.0f} ms trên {len(queries)} truy vấn",
        )
    except Exception as e:
        return Metric("Tốc độ tìm kiếm", "N/A", "< 30 000 ms", None, str(e))


# ── M3: Độ chính xác auto-tag ─────────────────────────────────────────────────

def measure_tag_accuracy(notes: list[vault_io.Note]) -> Metric:
    """% tag tuân thủ namespace convention (project/ area/ domain/ type/)."""
    PREFIXES = ("project/", "area/", "domain/", "type/")
    total = valid = 0
    for n in notes:
        for tag in n.tags:
            total += 1
            if any(tag.startswith(p) for p in PREFIXES):
                valid += 1
    if total == 0:
        return Metric("Độ chính xác auto-tag", "N/A", "> 80%", None, "Không có tag nào")
    ratio = valid / total
    return Metric(
        "Độ chính xác auto-tag",
        ratio, "> 80%",
        ratio > 0.80,
        f"{valid}/{total} tag đúng namespace",
    )


# ── M4: PKG Coverage ──────────────────────────────────────────────────────────

def measure_pkg_coverage(notes: list[vault_io.Note]) -> Metric:
    """% note CỦA VAULT hiện diện trong graph (intersection-based, luôn ≤ 100%).

    Trước đây tính count(:Note)/len(notes) → có thể >100% nếu graph còn node rác
    từ lần build cũ. Nay chỉ đếm title vault thực sự khớp :Note.
    """
    try:
        from .graph import existing_note_titles, get_session

        with get_session() as session:
            graph_titles = existing_note_titles(session)

        vault_titles = {n.title for n in notes}
        covered = len(vault_titles & graph_titles)
        ratio = covered / len(vault_titles) if vault_titles else 0.0
        return Metric(
            "PKG Coverage",
            ratio, "> 70%",
            ratio > 0.70,
            f"{covered}/{len(vault_titles)} note vault có trong Neo4j",
        )
    except Exception as e:
        return Metric("PKG Coverage", "N/A", "> 70%", None, str(e))


# ── M5: Retrieval Precision (top-5) ──────────────────────────────────────────

def measure_retrieval_precision(notes: list[vault_io.Note], vault: Path) -> Metric:
    """Trong top-5 cosine neighbors, bao nhiêu % là note đã được gán `related`."""
    anchors = [(n, _related_titles(n)) for n in notes if _related_titles(n)]
    if not anchors:
        return Metric(
            "Retrieval precision (top-5)",
            "N/A", "> 60%", None,
            "Không có note nào có `related` field làm ground truth",
        )
    try:
        from .linking import find_related

        found = total = 0
        for note, rels in anchors[:5]:  # sample tối đa 5 note để tránh chậm
            try:
                top5 = {r.note.title for r in find_related(note, vault)[:5]}
                for rt in rels:
                    total += 1
                    if rt in top5:
                        found += 1
            except Exception:
                continue

        if total == 0:
            return Metric("Retrieval precision (top-5)", "N/A", "> 60%", None, "Không đủ dữ liệu")
        ratio = found / total
        return Metric(
            "Retrieval precision (top-5)",
            ratio, "> 60%",
            ratio > 0.60,
            f"{found}/{total} related notes nằm trong top-5 cosine",
        )
    except Exception as e:
        return Metric("Retrieval precision (top-5)", "N/A", "> 60%", None, str(e))


# ── Semantic metrics (LLM-as-judge) — chỉ chạy khi --semantic ───────────────

_PROMPTS_DIR = Path(__file__).parent.parent / "prompts"
_SEMANTIC_SAMPLE = 3  # số note mẫu cho mỗi semantic metric (tiết kiệm LLM call)


def _score_from_text(raw: str) -> float | None:
    """Trích số 0-1 đầu tiên từ output của LLM-judge."""
    m = re.search(r"\b(0(?:\.\d+)?|1(?:\.0+)?)\b", raw)
    return float(m.group(1)) if m else None


def eval_tag_quality(notes: list[vault_io.Note], vault: Path) -> Metric:
    """LLM-as-judge: tag gợi ý có sát nội dung note không? Trung bình 0-1.

    Khác `measure_tag_accuracy` (chỉ đo namespace compliance — proxy cấu trúc).
    """
    try:
        from . import llm
        from .tagging import collect_tags, suggest_tags

        existing = collect_tags(vault)
        sample = [n for n in notes if n.body.strip()][:_SEMANTIC_SAMPLE]
        if not sample:
            return Metric("Tag quality (LLM judge)", "N/A", "> 0.70", None,
                          "Không có note nội dung để đánh giá", kind="semantic")

        template = (_PROMPTS_DIR / "tag_eval.txt").read_text(encoding="utf-8")
        scores: list[float] = []
        for n in sample:
            try:
                sugg = suggest_tags(n, existing)
                if not sugg:
                    continue
                judge = llm.complete(template.format(
                    title=n.title, body=n.body[:1500],
                    tags=", ".join(s.tag for s in sugg),
                ))
                s = _score_from_text(judge)
                if s is not None:
                    scores.append(s)
            except Exception:
                continue

        if not scores:
            return Metric("Tag quality (LLM judge)", "N/A", "> 0.70", None,
                          "LLM không trả về điểm hợp lệ", kind="semantic")
        avg = sum(scores) / len(scores)
        return Metric(
            "Tag quality (LLM judge)", avg, "> 0.70", avg > 0.70,
            f"Trung bình {len(scores)} note, mỗi note {len(sample[0].tags)}-5 tag gợi ý",
            kind="semantic",
        )
    except Exception as e:
        return Metric("Tag quality (LLM judge)", "N/A", "> 0.70", None, str(e), kind="semantic")


def eval_blind_qa(notes: list[vault_io.Note]) -> Metric:
    """End-to-end GraphRAG: LLM sinh câu hỏi từ note → ask → judge đúng + cite nguồn.

    Đo CHẤT LƯỢNG truy hồi thực sự (không chỉ latency hay coverage).
    """
    try:
        from . import llm
        from .graph import get_session
        from .query import ask as _ask

        gen_t = (_PROMPTS_DIR / "qa_generate.txt").read_text(encoding="utf-8")
        judge_t = (_PROMPTS_DIR / "qa_judge.txt").read_text(encoding="utf-8")

        sample = [n for n in notes if len(n.body.strip()) > 200][:_SEMANTIC_SAMPLE]
        if not sample:
            return Metric("Blind QA (GraphRAG end-to-end)", "N/A", "> 0.50", None,
                          "Không có note đủ nội dung", kind="semantic")

        scores: list[float] = []
        with get_session() as session:
            for n in sample:
                try:
                    question = llm.complete(gen_t.format(title=n.title, body=n.body[:1500])).strip()
                    if not question:
                        continue
                    result = _ask(question, session)
                    judge = llm.complete(judge_t.format(
                        question=question,
                        source_note=n.title,
                        answer=result.answer[:1500],
                        cited=", ".join(result.source_notes) or "(không có)",
                    ))
                    s = _score_from_text(judge)
                    if s is not None:
                        scores.append(s)
                except Exception:
                    continue

        if not scores:
            return Metric("Blind QA (GraphRAG end-to-end)", "N/A", "> 0.50", None,
                          "Không chấm được câu trả lời nào", kind="semantic")
        avg = sum(scores) / len(scores)
        return Metric(
            "Blind QA (GraphRAG end-to-end)", avg, "> 0.50", avg > 0.50,
            f"Trung bình {len(scores)}/{len(sample)} cặp Q-A được chấm",
            kind="semantic",
        )
    except Exception as e:
        return Metric(
            "Blind QA (GraphRAG end-to-end)", "N/A", "> 0.50", None, str(e),
            kind="semantic",
        )


# ── Report ────────────────────────────────────────────────────────────────────

_CAVEAT = (
    "> **Lưu ý đọc số.** Nhóm **Cấu trúc** là proxy rẻ-deterministic (format, "
    "coverage, latency) — đo *cái dễ đo*, không phải chất lượng AI thật sự. "
    "Nhóm **Ngữ nghĩa** dùng LLM-as-judge để đo chất lượng output (chỉ chạy "
    "khi `sb measure --semantic`). Trên seed vault nhỏ, các con số mang tính "
    "tham khảo; chất lượng thật cần vault lớn + `--semantic` chạy nhiều lần."
)


def _row(m: Metric) -> str:
    return "| {n} | **{v}** | {t} | {s} | {d} |".format(
        n=m.name,
        v=_pct(m.value) if isinstance(m.value, float) else m.value,
        t=m.target,
        s="✅" if m.passed is True else "❌" if m.passed is False else "—",
        d=m.detail,
    )


def _table(metrics: list[Metric]) -> str:
    if not metrics:
        return "_(không có chỉ số nào — chạy `sb measure --semantic` để bật.)_"
    return (
        "| Chỉ số | Giá trị | Target | Kết quả | Ghi chú |\n"
        "|---|---|---|---|---|\n"
        + "\n".join(_row(m) for m in metrics)
    )


def render_report(metrics: list[Metric], run_date: str, n_notes: int) -> str:
    structural = [m for m in metrics if m.kind == "structural"]
    semantic = [m for m in metrics if m.kind == "semantic"]

    detail_blocks = "\n".join(
        (
            f"### {m.name}  _({m.kind})_\n"
            f"- **Giá trị:** {_pct(m.value) if isinstance(m.value, float) else m.value}\n"
            f"- **Target:** {m.target}\n"
            f"- **Kết quả:** "
            f"{'✅ Đạt' if m.passed is True else '❌ Chưa đạt' if m.passed is False else '— N/A'}\n"
            f"- **Ghi chú:** {m.detail}\n"
        )
        for m in metrics
    )

    passed = sum(1 for m in metrics if m.passed is True)
    failed = sum(1 for m in metrics if m.passed is False)
    na = sum(1 for m in metrics if m.passed is None)

    return (
        f"# Measurement Report — Second Brain\n\n"
        f"**Ngày chạy:** {run_date}  \n"
        f"**Vault:** {n_notes} notes  \n"
        f"**Tóm tắt:** {passed} đạt · {failed} chưa đạt · {na} N/A\n\n"
        f"{_CAVEAT}\n\n"
        f"## Cấu trúc (proxy metrics)\n\n{_table(structural)}\n\n"
        f"## Ngữ nghĩa (LLM-as-judge)\n\n{_table(semantic)}\n\n"
        f"## Chi tiết từng chỉ số\n\n"
        f"{detail_blocks}\n"
        f"---\n"
        f"*Tự động tạo bởi `scripts/measure.py` ngày {run_date}.*\n"
    )


# ── Entry ─────────────────────────────────────────────────────────────────────

def run_all(vault: Path, semantic: bool = False) -> tuple[list[Metric], int]:
    notes = list(vault_io.iter_notes(vault))
    metrics: list[Metric] = [
        measure_reuse_rate(notes),
        measure_search_speed(),
        measure_tag_accuracy(notes),
        measure_pkg_coverage(notes),
        measure_retrieval_precision(notes, vault),
    ]
    if semantic:
        metrics.append(eval_tag_quality(notes, vault))
        metrics.append(eval_blind_qa(notes))
    return metrics, len(notes)


def main(semantic: bool = False) -> None:
    settings = get_settings()
    vault = settings.vault_path

    if not vault.is_dir():
        print(f"[lỗi] Vault không tìm thấy tại {vault}. Chạy `sb init --create` trước.")
        sys.exit(1)

    print(f"Vault: {vault}")
    print(f"Đang đo lường ({'cấu trúc + ngữ nghĩa' if semantic else 'cấu trúc'})...")

    metrics, n_notes = run_all(vault, semantic=semantic)

    run_date = date.today().isoformat()
    report = render_report(metrics, run_date, n_notes)

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(report, encoding="utf-8")

    # Console table
    col_w = 36
    print(f"\n{'Chỉ số':<{col_w}} {'Giá trị':>12}  {'Target':>15}  Kết quả")
    print("-" * 72)
    for m in metrics:
        val = _pct(m.value) if isinstance(m.value, float) else str(m.value)
        status = "✅" if m.passed is True else "❌" if m.passed is False else "—"
        print(f"{m.name:<{col_w}} {val:>12}  {m.target:>15}  {status}")
    print("-" * 72)
    passed = sum(1 for m in metrics if m.passed is True)
    failed = sum(1 for m in metrics if m.passed is False)
    na = sum(1 for m in metrics if m.passed is None)
    print(f"Kết quả: {passed} đạt / {failed} chưa đạt / {na} N/A")
    print(f"\nBáo cáo: {REPORT_PATH.relative_to(ROOT)}")
