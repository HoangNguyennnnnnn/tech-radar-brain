"""Test Phase 8 — Autonomous Insight Agent."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import MagicMock

from secondbrain.insight_agent import (
    InsightReport,
    detect_contradictions,
    detect_orphan_notes,
    format_insight_report,
    run_insight_agent,
)


def test_insight_report_structure():
    """Verify InsightReport dataclass fields."""
    report = InsightReport(
        new_concepts=["Concept A", "Concept B"],
        orphan_notes=["Note X"],
        contradictions=[{"src": "A", "tgt": "B", "rationale": "conflict"}],
        overdue_reviews=[{"title": "Old Note", "days_overdue": 10, "confidence": "high"}],
        total_notes=25,
        generated_at="2026-05-28",
    )

    assert len(report.new_concepts) == 2
    assert len(report.orphan_notes) == 1
    assert len(report.contradictions) == 1
    assert len(report.overdue_reviews) == 1
    assert report.total_notes == 25


def test_detect_orphan_notes_empty():
    """detect_orphan_notes gracefully handles no graph."""
    session = None
    orphans = detect_orphan_notes(Path("."), session)
    assert orphans == []


def test_detect_orphan_notes_with_results():
    """detect_orphan_notes queries Neo4j and returns titles."""
    session = MagicMock()
    session.run.return_value.data.return_value = [
        {"title": "Orphan1"},
        {"title": "Orphan2"},
    ]

    orphans = detect_orphan_notes(Path("."), session)

    assert len(orphans) == 2
    assert "Orphan1" in orphans


def test_detect_contradictions_empty():
    """detect_contradictions returns empty list if no graph."""
    session = None
    pairs = detect_contradictions(session)
    assert pairs == []


def test_detect_contradictions_with_results():
    """detect_contradictions queries CONTRADICTS edges."""
    session = MagicMock()
    session.run.return_value.data.return_value = [
        {"src": "Idea A", "tgt": "Idea B", "rationale": "opposite claims"},
    ]

    pairs = detect_contradictions(session)

    assert len(pairs) == 1
    assert pairs[0]["src"] == "Idea A"
    assert pairs[0]["tgt"] == "Idea B"


def test_format_insight_report_with_concepts():
    """format_insight_report includes new concepts section."""
    report = InsightReport(
        new_concepts=["Concept A"],
        total_notes=10,
        generated_at="2026-05-28",
    )

    md = format_insight_report(report)

    assert "New Concepts" in md
    assert "Concept A" in md


def test_format_insight_report_with_contradictions():
    """format_insight_report includes contradictions section."""
    report = InsightReport(
        contradictions=[{"src": "A", "tgt": "B", "rationale": "conflict"}],
        total_notes=10,
        generated_at="2026-05-28",
    )

    md = format_insight_report(report)

    assert "Contradictions" in md
    assert "A" in md
    assert "B" in md


def test_run_insight_agent_empty_vault(tmp_path):
    """run_insight_agent handles empty vault gracefully."""
    vault = tmp_path / "vault"
    vault.mkdir()

    report = run_insight_agent(vault, session=None)

    assert report.total_notes == 0
    assert report.new_concepts == []
    assert report.orphan_notes == []
