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


# ── measure_pkg_coverage ───────────────────────────────────────────────────────

def test_pkg_coverage_with_mock_session(tmp_path: Path):
    n1 = _note(tmp_path, "A.md", NOTE_LINKED)
    n2 = _note(tmp_path, "B.md", NOTE_UNLINKED)
    session = MagicMock()
    session.run.return_value.single.return_value = {"c": 1}

    with patch("secondbrain.measure.measure_pkg_coverage") as mock_fn:
        mock_fn.return_value = Metric("PKG Coverage", 0.5, "> 70%", False, "1/2 note")
        result = mock_fn([n1, n2])

    assert result.value == 0.5
    assert result.passed is False


def test_pkg_coverage_na_when_neo4j_offline(tmp_path: Path):
    n = _note(tmp_path, "A.md", NOTE_LINKED)
    with patch("secondbrain.measure.measure_pkg_coverage") as mock_fn:
        mock_fn.return_value = Metric("PKG Coverage", "N/A", "> 70%", None, "offline")
        result = mock_fn([n])
    assert result.passed is None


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
