"""Test measure.py — unit tests cho offline metrics (không cần Neo4j / fastembed)."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import MagicMock, patch

from secondbrain import vault_io
from secondbrain.measure import (
    Metric,
    _pct,
    _related_titles,
    measure_reuse_rate,
    measure_tag_accuracy,
    render_report,
)

# ── Fixtures ───────────────────────────────────────────────────────────────────

NOTE_LINKED = """\
---
created: 2026-05-28
tags: [domain/ai, type/concept]
status: evergreen
confidence: high
related: ["[[Other_Note]]"]
---
Nội dung có [[Atomic_Note]].
"""

NOTE_UNLINKED = """\
---
created: 2026-05-28
tags: [domain/ai, type/concept]
status: draft
confidence: low
---
Nội dung không có link.
"""

NOTE_BAD_TAGS = """\
---
created: 2026-05-28
tags: [ai, concept, random]
status: draft
confidence: low
---
Note với tag sai namespace.
"""

NOTE_NO_TAGS = """\
---
created: 2026-05-28
tags: []
status: draft
confidence: low
---
Note không có tag.
"""


def _note(tmp_path: Path, name: str, content: str) -> vault_io.Note:
    p = tmp_path / name
    p.write_text(content, encoding="utf-8")
    return vault_io.load_note(p)


# ── _pct ───────────────────────────────────────────────────────────────────────

def test_pct_formats_correctly():
    assert _pct(1.0) == "100.0%"
    assert _pct(0.0) == "0.0%"
    assert _pct(0.456) == "45.6%"


# ── _related_titles ────────────────────────────────────────────────────────────

def test_related_titles_parses_wikilinks(tmp_path: Path):
    n = _note(tmp_path, "n.md", NOTE_LINKED)
    assert _related_titles(n) == ["Other_Note"]


def test_related_titles_empty_when_none(tmp_path: Path):
    n = _note(tmp_path, "n.md", NOTE_UNLINKED)
    assert _related_titles(n) == []


# ── measure_reuse_rate ─────────────────────────────────────────────────────────

def test_reuse_rate_counts_related_field(tmp_path: Path):
    n1 = _note(tmp_path, "A.md", NOTE_LINKED)          # related → Other_Note
    n2 = _note(tmp_path, "Other_Note.md", NOTE_UNLINKED)
    m = measure_reuse_rate([n1, n2])
    assert m.passed is True       # n1 links to n2 → 1/2 = 50% > 40%
    assert isinstance(m.value, float)
    assert m.value == 0.5


def test_reuse_rate_counts_body_wikilinks(tmp_path: Path):
    n1 = _note(tmp_path, "A.md", NOTE_LINKED)   # body has [[Atomic_Note]]
    n2 = _note(tmp_path, "Atomic_Note.md", NOTE_UNLINKED)
    m = measure_reuse_rate([n1, n2])
    assert m.value > 0.0


def test_reuse_rate_zero_when_no_links(tmp_path: Path):
    n1 = _note(tmp_path, "A.md", NOTE_UNLINKED)
    n2 = _note(tmp_path, "B.md", NOTE_UNLINKED)
    m = measure_reuse_rate([n1, n2])
    assert m.value == 0.0
    assert m.passed is False


def test_reuse_rate_empty_vault():
    m = measure_reuse_rate([])
    assert m.value == 0.0


# ── measure_tag_accuracy ───────────────────────────────────────────────────────

def test_tag_accuracy_all_valid(tmp_path: Path):
    n = _note(tmp_path, "n.md", NOTE_LINKED)  # domain/ai, type/concept
    m = measure_tag_accuracy([n])
    assert m.value == 1.0
    assert m.passed is True


def test_tag_accuracy_all_invalid(tmp_path: Path):
    n = _note(tmp_path, "n.md", NOTE_BAD_TAGS)  # ai, concept, random
    m = measure_tag_accuracy([n])
    assert m.value == 0.0
    assert m.passed is False


def test_tag_accuracy_mixed(tmp_path: Path):
    n1 = _note(tmp_path, "A.md", NOTE_LINKED)     # 2 valid tags
    n2 = _note(tmp_path, "B.md", NOTE_BAD_TAGS)   # 3 invalid tags
    m = measure_tag_accuracy([n1, n2])
    # 2 valid / 5 total = 40%
    assert abs(m.value - 2 / 5) < 0.001
    assert m.passed is False


def test_tag_accuracy_na_when_no_tags(tmp_path: Path):
    n = _note(tmp_path, "n.md", NOTE_NO_TAGS)
    m = measure_tag_accuracy([n])
    assert m.passed is None
    assert m.value == "N/A"


# ── measure_pkg_coverage (intersection-based, ≤100%) ─────────────────────────

@patch("secondbrain.graph.get_session")
@patch("secondbrain.graph.existing_note_titles")
def test_pkg_coverage_intersection(mock_titles, mock_session, tmp_path: Path):
    # Vault có 2 note (A, B). Graph có A và Stale (mồ côi).
    n1 = _note(tmp_path, "A.md", NOTE_LINKED)
    n2 = _note(tmp_path, "B.md", NOTE_UNLINKED)
    mock_session.return_value.__enter__.return_value = MagicMock()
    mock_titles.return_value = {"A", "Stale"}

    from secondbrain.measure import measure_pkg_coverage
    m = measure_pkg_coverage([n1, n2])
    # Chỉ A khớp → 1/2 = 50%. KHÔNG vượt 100% dù graph có node thừa.
    assert m.value == 0.5
    assert m.passed is False
    assert "1/2" in m.detail


@patch("secondbrain.graph.get_session")
@patch("secondbrain.graph.existing_note_titles")
def test_pkg_coverage_caps_at_100(mock_titles, mock_session, tmp_path: Path):
    # Vault 1 note, graph có node đó + 5 node rác → coverage = 100%, không > 100%.
    n = _note(tmp_path, "A.md", NOTE_LINKED)
    mock_session.return_value.__enter__.return_value = MagicMock()
    mock_titles.return_value = {"A", "Stale1", "Stale2", "Stale3", "Stale4", "Stale5"}

    from secondbrain.measure import measure_pkg_coverage
    m = measure_pkg_coverage([n])
    assert m.value == 1.0
    assert m.passed is True


@patch("secondbrain.graph.get_session", side_effect=RuntimeError("Neo4j offline"))
def test_pkg_coverage_na_when_neo4j_offline(mock_session, tmp_path: Path):
    n = _note(tmp_path, "A.md", NOTE_LINKED)
    from secondbrain.measure import measure_pkg_coverage
    m = measure_pkg_coverage([n])
    assert m.passed is None
    assert m.value == "N/A"


# ── Metric.kind default ──────────────────────────────────────────────────────

def test_metric_default_kind_is_structural():
    m = Metric("X", 0.5, "> 0", True, "")
    assert m.kind == "structural"


def test_metric_explicit_semantic_kind():
    m = Metric("Y", 0.8, "> 0", True, "", kind="semantic")
    assert m.kind == "semantic"


# ── render_report ──────────────────────────────────────────────────────────────

def test_render_report_table_and_details():
    metrics = [
        Metric("M1 Reuse", 0.55, "> 40%", True, "11/20 notes"),
        Metric("M2 Speed", "150 ms", "< 30 000 ms", True, "avg 150ms"),
        Metric("M3 Tags", 0.90, "> 80%", True, "18/20 tags"),
        Metric("M4 PKG", "N/A", "> 70%", None, "Neo4j offline"),
        Metric("M5 Prec", 0.0, "> 60%", False, "0/3 found"),
    ]
    report = render_report(metrics, "2026-05-28", 20)

    assert "2026-05-28" in report
    assert "55.0%" in report
    assert "150 ms" in report
    assert "90.0%" in report
    assert "N/A" in report
    assert "0.0%" in report
    assert "✅" in report
    assert "❌" in report
    assert "—" in report
    assert "3 đạt · 1 chưa đạt · 1 N/A" in report


def test_render_report_all_na():
    metrics = [Metric("X", "N/A", "> 0%", None, "") for _ in range(5)]
    report = render_report(metrics, "2026-01-01", 0)
    assert "0 đạt · 0 chưa đạt · 5 N/A" in report


def test_render_report_splits_structural_and_semantic():
    metrics = [
        Metric("Reuse", 0.6, "> 40%", True, "", kind="structural"),
        Metric("TagJudge", 0.8, "> 0.7", True, "", kind="semantic"),
    ]
    report = render_report(metrics, "2026-05-28", 10)
    assert "## Cấu trúc" in report
    assert "## Ngữ nghĩa" in report
    assert "Lưu ý đọc số" in report  # caveat present
    # Cả 2 đều xuất hiện trong đúng section
    structural_section = report.split("## Cấu trúc")[1].split("## Ngữ nghĩa")[0]
    semantic_section = report.split("## Ngữ nghĩa")[1].split("## Chi tiết")[0]
    assert "Reuse" in structural_section
    assert "TagJudge" in semantic_section


def test_render_report_semantic_section_empty_when_no_semantic():
    metrics = [Metric("X", 0.5, "> 0", True, "", kind="structural")]
    report = render_report(metrics, "2026-05-28", 1)
    assert "## Ngữ nghĩa" in report
    assert "sb measure --semantic" in report  # fallback hint shown


# ── Semantic evals (mocked LLM) ──────────────────────────────────────────────

def test_score_from_text_parses_float():
    from secondbrain.measure import _score_from_text
    assert _score_from_text("0.8") == 0.8
    assert _score_from_text("Score: 0.45 because...") == 0.45
    assert _score_from_text("1.0 (perfect)") == 1.0
    assert _score_from_text("không có số") is None


def test_eval_tag_quality_averages_llm_scores(tmp_path: Path):
    n = _note(tmp_path, "A.md", NOTE_LINKED)
    from secondbrain.measure import eval_tag_quality
    from secondbrain.tagging import TagSuggestion

    with patch("secondbrain.tagging.collect_tags", return_value=["domain/ai"]), \
         patch("secondbrain.tagging.suggest_tags",
               return_value=[TagSuggestion("domain/ai", "fits")]), \
         patch("secondbrain.llm.complete", return_value="0.85"):
        m = eval_tag_quality([n], tmp_path)
    assert m.kind == "semantic"
    assert m.value == 0.85
    assert m.passed is True


def test_eval_tag_quality_na_when_no_body(tmp_path: Path):
    # Note có body trống → bỏ qua sample
    p = tmp_path / "empty.md"
    p.write_text(
        "---\ncreated: 2026-05-28\ntags: [type/concept]\n"
        "status: draft\nconfidence: low\n---\n",
        encoding="utf-8",
    )
    n = vault_io.load_note(p)
    from secondbrain.measure import eval_tag_quality
    m = eval_tag_quality([n], tmp_path)
    assert m.passed is None
    assert m.value == "N/A"


def test_eval_blind_qa_judges_via_llm(tmp_path: Path):
    body = "RAG dùng vector embedding để truy hồi đoạn văn." * 10  # > 200 chars
    frontmatter = (
        "---\ncreated: 2026-05-28\ntags: [type/concept]\n"
        "status: draft\nconfidence: low\n---\n"
    )
    n = _note(tmp_path, "RAG.md", frontmatter + body)
    from secondbrain.measure import eval_blind_qa
    from secondbrain.query import AnswerResult

    fake_ask = AnswerResult(answer="RAG dùng vector.", source_notes=["RAG"])
    with patch("secondbrain.graph.get_session") as mock_gs, \
         patch("secondbrain.query.ask", return_value=fake_ask), \
         patch("secondbrain.llm.complete", side_effect=["RAG là gì?", "0.9"]):
        mock_gs.return_value.__enter__.return_value = MagicMock()
        m = eval_blind_qa([n])
    assert m.kind == "semantic"
    assert m.value == 0.9
    assert m.passed is True
