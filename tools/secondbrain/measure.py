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
    """% note đã được upsert vào Neo4j (tồn tại Node :Note)."""
    try:
        from .graph import get_session

        with get_session() as session:
            row = session.run("MATCH (n:Note) RETURN count(n) AS c").single()
            in_graph = row["c"] if row else 0

        ratio = in_graph / len(notes) if notes else 0.0
        return Metric(
            "PKG Coverage",
            ratio, "> 70%",
            ratio > 0.70,
            f"{in_graph}/{len(notes)} note trong Neo4j",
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


# ── Report ────────────────────────────────────────────────────────────────────

def render_report(metrics: list[Metric], run_date: str, n_notes: int) -> str:
    rows = "\n".join(
        "| {n} | **{v}** | {t} | {s} | {d} |".format(
            n=m.name,
            v=_pct(m.value) if isinstance(m.value, float) else m.value,
            t=m.target,
            s="✅" if m.passed is True else "❌" if m.passed is False else "—",
            d=m.detail,
        )
        for m in metrics
    )

    detail_blocks = "\n".join(
        (
            f"### {m.name}\n"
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
        f"## Bảng tổng hợp\n\n"
        f"| Chỉ số | Giá trị | Target | Kết quả | Ghi chú |\n"
        f"|---|---|---|---|---|\n"
        f"{rows}\n\n"
        f"## Chi tiết từng chỉ số\n\n"
        f"{detail_blocks}\n"
        f"---\n"
        f"*Tự động tạo bởi `scripts/measure.py` ngày {run_date}.*\n"
    )


# ── Entry ─────────────────────────────────────────────────────────────────────

def run_all(vault: Path) -> tuple[list[Metric], int]:
    notes = list(vault_io.iter_notes(vault))
    metrics = [
        measure_reuse_rate(notes),
        measure_search_speed(),
        measure_tag_accuracy(notes),
        measure_pkg_coverage(notes),
        measure_retrieval_precision(notes, vault),
    ]
    return metrics, len(notes)


def main() -> None:
    settings = get_settings()
    vault = settings.vault_path

    if not vault.is_dir():
        print(f"[lỗi] Vault không tìm thấy tại {vault}. Chạy `sb init --create` trước.")
        sys.exit(1)

    print(f"Vault: {vault}")
    print("Đang đo lường 5 chỉ số...")

    metrics, n_notes = run_all(vault)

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
