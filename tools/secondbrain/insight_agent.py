"""Phase 8 — Autonomous Insight Agent.

Runs nightly to detect patterns:
- New concepts (created in last N days)
- Orphan notes (no relationships)
- Contradiction pairs + rationale
- Overdue reviews

Output: structured JSON report for LLM synthesis.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path
from typing import Any

from . import vault_io


@dataclass
class InsightReport:
    """Autonomous insight detection report."""
    new_concepts: list[str] = field(default_factory=list)
    orphan_notes: list[str] = field(default_factory=list)
    contradictions: list[dict[str, str]] = field(default_factory=list)
    overdue_reviews: list[dict[str, Any]] = field(default_factory=list)
    total_notes: int = 0
    generated_at: str = ""


def detect_new_concepts(vault: Path, days: int = 7) -> list[str]:
    """Find notes created in last N days.

    Args:
        vault: Vault path
        days: Look-back window (default 7 days)

    Returns:
        List of note titles
    """
    cutoff = date.today() - timedelta(days=days)
    new = []

    try:
        for note in vault_io.iter_notes(vault):
            from .review import _parse_date
            created = _parse_date(note.meta.get("created"))
            if created and created >= cutoff:
                new.append(note.title)
    except Exception:
        pass

    return new


def detect_orphan_notes(vault: Path, session: Any = None) -> list[str]:
    """Find notes with no relationships in graph.

    Args:
        vault: Vault path
        session: Neo4j session (optional)

    Returns:
        List of orphan note titles
    """
    orphans = []

    try:
        if not session:
            return orphans

        # Find :Note nodes with no relationships
        result = session.run(
            """
            MATCH (n:Note)
            WHERE NOT (n)-[]-()
            RETURN n.title AS title
            """
        )
        orphans = [r["title"] for r in result.data()]

    except Exception:
        pass

    return orphans


def detect_contradictions(session: Any = None) -> list[dict[str, str]]:
    """List contradictions from graph.

    Args:
        session: Neo4j session (optional)

    Returns:
        List of dicts {src, tgt, rationale}
    """
    pairs = []

    try:
        if not session:
            return pairs

        result = session.run(
            """
            MATCH (a)-[r:CONTRADICTS]->(b)
            RETURN a.name AS src, b.name AS tgt,
                   coalesce(r.rationale, 'No rationale recorded') AS rationale
            LIMIT 20
            """
        )
        pairs = [
            {"src": r["src"], "tgt": r["tgt"], "rationale": r["rationale"]}
            for r in result.data()
        ]

    except Exception:
        pass

    return pairs


def detect_overdue_reviews(vault: Path) -> list[dict[str, Any]]:
    """Find notes due for review (from Phase 5 spaced repetition).

    Args:
        vault: Vault path

    Returns:
        List of dicts {title, days_overdue, confidence}
    """
    overdue = []

    try:
        from .review import list_due_in_vault
        due_notes = list_due_in_vault(vault)
        overdue = [
            {
                "title": d.note.title,
                "days_overdue": d.days_overdue,
                "confidence": d.note.meta.get("confidence", "unknown"),
            }
            for d in due_notes[:10]
        ]

    except Exception:
        pass

    return overdue


def run_insight_agent(vault: Path, session: Any = None) -> InsightReport:
    """Run autonomous insight detection.

    Args:
        vault: Vault path
        session: Neo4j session (optional)

    Returns:
        InsightReport with all detections
    """
    report = InsightReport(generated_at=date.today().isoformat())

    # Count total notes
    try:
        report.total_notes = len(list(vault_io.iter_notes(vault)))
    except Exception:
        pass

    # Detect patterns
    report.new_concepts = detect_new_concepts(vault, days=7)
    report.orphan_notes = detect_orphan_notes(vault, session)
    report.contradictions = detect_contradictions(session)
    report.overdue_reviews = detect_overdue_reviews(vault)

    return report


def format_insight_report(report: InsightReport) -> str:
    """Format report as human-readable markdown.

    Args:
        report: InsightReport

    Returns:
        Markdown string
    """
    lines = [
        f"# Autonomous Insight Report — {report.generated_at}",
        f"\n**Vault:** {report.total_notes} notes total\n",
    ]

    if report.new_concepts:
        lines.append(f"## 🆕 New Concepts ({len(report.new_concepts)})\n")
        for title in report.new_concepts:
            lines.append(f"- {title}")
        lines.append("")

    if report.orphan_notes:
        lines.append(f"## 🏝️ Orphan Notes ({len(report.orphan_notes)})\n")
        lines.append("_Notes with no relationships in graph_\n")
        for title in report.orphan_notes[:10]:
            lines.append(f"- {title}")
        lines.append("")

    if report.contradictions:
        lines.append(f"## ⚠️ Contradictions ({len(report.contradictions)})\n")
        for pair in report.contradictions:
            lines.append(f"- **{pair['src']}** ↔️ **{pair['tgt']}**")
            lines.append(f"  - {pair['rationale']}")
        lines.append("")

    if report.overdue_reviews:
        lines.append(f"## 📚 Overdue Reviews ({len(report.overdue_reviews)})\n")
        for item in report.overdue_reviews:
            lines.append(
                f"- {item['title']} ({item['confidence']}) "
                f"— {item['days_overdue']} days overdue"
            )
        lines.append("")

    return "\n".join(lines)
