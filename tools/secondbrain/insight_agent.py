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
    knowledge_gaps: list[str] = field(default_factory=list)  # Phase 11C
    stale_triples: list[dict[str, str]] = field(default_factory=list)  # Phase 18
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


def detect_stale_triples(session: Any = None, older_than_days: int = 365) -> list[dict[str, str]]:
    """Phase 18: Tìm triple có valid_from cũ (potential outdated knowledge).

    Args:
        session: Neo4j session
        older_than_days: Triple cũ hơn ngưỡng này → flag

    Returns:
        List of dicts {src, rel, tgt, valid_from}
    """
    stale: list[dict[str, str]] = []
    if not session:
        return stale

    try:
        from datetime import date, timedelta

        cutoff = (date.today() - timedelta(days=older_than_days)).isoformat()
        rows = session.run(
            "MATCH (a)-[r]->(b)"
            " WHERE r.valid_from IS NOT NULL AND r.valid_from < $cutoff"
            " RETURN a.name AS src, type(r) AS rel, b.name AS tgt,"
            "        r.valid_from AS valid_from"
            " ORDER BY r.valid_from ASC"
            " LIMIT 20",
            cutoff=cutoff,
        ).data()
        stale = [
            {
                "src": r["src"],
                "rel": r["rel"],
                "tgt": r["tgt"],
                "valid_from": r["valid_from"],
            }
            for r in rows
        ]
    except Exception:
        pass

    return stale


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
    report.knowledge_gaps = detect_knowledge_gaps(vault, session=session)  # Phase 11C
    report.stale_triples = detect_stale_triples(session)  # Phase 18

    return report


def detect_knowledge_gaps(
    vault: Path,
    query_history_path: Path | None = None,
    session: Any = None,
) -> list[str]:
    """Phase 11C: So sánh query history với community summaries → tìm knowledge gaps.

    Logic:
    1. Đọc recent queries từ _Meta/query_history.jsonl
    2. Tìm queries không có source_notes (câu trả lời không có nguồn = gap)
    3. So sánh với community member_names → topics không covered = gap

    Returns:
        List of topic strings describing knowledge gaps
    """
    gaps: list[str] = []

    try:
        # 1. Tìm queries không có source notes
        cache_path = query_history_path or (vault / "_Meta" / "query_history.jsonl")
        if cache_path.exists():
            import json as _json
            lines = cache_path.read_text(encoding="utf-8").strip().splitlines()
            unanswered = []
            for line in lines:
                try:
                    entry = _json.loads(line)
                    if not entry.get("source_notes"):
                        unanswered.append(entry.get("question", ""))
                except Exception:
                    pass
            for q in unanswered[:5]:
                if q:
                    gaps.append(f"Unanswered query: {q[:100]}")

        # 2. Topics không xuất hiện trong vault nhưng liên quan qua graph
        if session:
            # Tìm entity nodes không có :Note liên kết → entity chưa được note về
            orphan_entities = session.run(
                "MATCH (e)"
                " WHERE any(l IN labels(e) WHERE l IN"
                "   ['Concept','Project','Person','Event','Idea'])"
                "   AND NOT (e)<-[:MENTIONS]-()"
                " RETURN e.name AS name LIMIT 10"
            ).data()
            for row in orphan_entities:
                gaps.append(f"Entity not documented: {row['name']}")

    except Exception:
        pass

    return gaps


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

    if report.knowledge_gaps:
        lines.append(f"## 🔍 Knowledge Gaps ({len(report.knowledge_gaps)})\n")
        lines.append("_Topics referenced but not yet documented_\n")
        for gap in report.knowledge_gaps:
            lines.append(f"- {gap}")
        lines.append("")

    if report.stale_triples:
        lines.append(f"## 🕰️ Stale Triples ({len(report.stale_triples)})\n")
        lines.append("_Có thể đã outdated — valid_from cũ_\n")
        for t in report.stale_triples[:10]:
            lines.append(
                f"- **{t['src']}** —[{t['rel']}]→ **{t['tgt']}** (from {t['valid_from']})"
            )
        lines.append("")

    return "\n".join(lines)
