"""Phase 5 — Contradiction detection + Weekly insight generation.

`sb contradictions` (list / --detect): liệt kê cạnh CONTRADICTS có sẵn,
hoặc dò mới bằng LLM trên các cặp note liên quan (cosine top-related).
`sb insight`: tóm tắt narrative tuần (chủ đề mới, note quá hạn review,
cộng đồng concept tiềm năng kết nối).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

from .vault_io import Note, iter_notes

_PROMPTS_DIR = Path(__file__).parent.parent / "prompts"
_INSIGHT_OUTPUT_DIR = "_Meta"


@dataclass
class ContradictionPair:
    src: str
    tgt: str
    rationale: str = ""


# ── Contradictions ─────────────────────────────────────────────────────────────

def list_existing_contradictions(session: Any) -> list[ContradictionPair]:
    """Đọc các cạnh CONTRADICTS đã có trong graph."""
    rows = session.run(
        "MATCH (a)-[r:CONTRADICTS]->(b)"
        " RETURN a.name AS src, b.name AS tgt, coalesce(r.rationale, '') AS r"
    ).data()
    return [ContradictionPair(r["src"], r["tgt"], r["r"]) for r in rows]


def detect_contradictions(
    vault: Path,
    session: Any,
    *,
    max_notes: int = 5,
    max_pairs_per_note: int = 3,
) -> list[ContradictionPair]:
    """LLM dò mâu thuẫn giữa mỗi note và top-related của nó. Upsert CONTRADICTS.

    Bounded: lấy `max_notes` note đầu để giới hạn LLM call.
    """
    from . import llm
    from .linking import find_related

    template = (_PROMPTS_DIR / "contradiction_detect.txt").read_text(encoding="utf-8")
    notes = list(iter_notes(vault))[:max_notes]
    found: list[ContradictionPair] = []

    for n in notes:
        try:
            related = find_related(n, vault)[:max_pairs_per_note]
        except Exception:
            continue
        for r in related:
            try:
                verdict = llm.complete(template.format(
                    title_a=n.title, body_a=n.body[:1200],
                    title_b=r.note.title, body_b=r.note.body[:1200],
                )).strip().lower()
            except Exception:
                continue
            if verdict.startswith("yes") or verdict.startswith("có"):
                rationale = verdict.split("\n", 1)[1].strip() if "\n" in verdict else ""
                _upsert_contradiction(session, n.title, r.note.title, rationale)
                found.append(ContradictionPair(n.title, r.note.title, rationale))
    return found


def _upsert_contradiction(session: Any, src: str, tgt: str, rationale: str) -> None:
    """Idempotent: MERGE cạnh CONTRADICTS giữa 2 entity bất kỳ (or Note fallback)."""
    session.run(
        "MATCH (a {name: $src})"
        " MATCH (b {name: $tgt})"
        " MERGE (a)-[r:CONTRADICTS]->(b)"
        " SET r.rationale = $rationale",
        src=src, tgt=tgt, rationale=rationale or "",
    )


# ── Weekly Insight ─────────────────────────────────────────────────────────────

def _recent_notes(vault: Path, days: int) -> list[Note]:
    today = date.today()
    out: list[Note] = []
    for n in iter_notes(vault):
        from .review import _parse_date
        created = _parse_date(n.meta.get("created"))
        if created and (today - created).days <= days:
            out.append(n)
    return out


def generate_insight(vault: Path, session: Any | None = None, *, days: int = 14) -> str:
    """LLM narrative tổng hợp tuần: chủ đề gần đây + community + note quá hạn."""
    from . import llm
    from .review import list_due_in_vault

    recent = _recent_notes(vault, days)
    due = list_due_in_vault(vault)

    community_lines: list[str] = []
    if session is not None:
        try:
            from .community import fetch_communities
            for c in fetch_communities(session)[:5]:
                community_lines.append(
                    f"- Community_{c.id} ({', '.join(c.member_names[:4])}): "
                    f"{(c.summary or '(chưa summary)')[:200]}"
                )
        except Exception:
            pass

    recent_block = "\n".join(
        f"- {n.title} (tags: {', '.join(n.tags)})" for n in recent
    ) or "(không có)"
    due_block = "\n".join(
        f"- {d.note.title} — quá hạn {d.days_overdue} ngày" for d in due[:10]
    ) or "(không có note nào đến hạn)"
    community_block = "\n".join(community_lines) or "(chưa có community nào)"

    template = (_PROMPTS_DIR / "insight_weekly.txt").read_text(encoding="utf-8")
    return llm.complete(template.format(
        days=days,
        recent=recent_block,
        due=due_block,
        communities=community_block,
    )).strip()


def save_insight(body: str, week: str, vault: Path) -> Path:
    """Lưu insight thành note trong _Meta/ với YAML frontmatter chuẩn."""
    today = date.today().isoformat()
    frontmatter = (
        "---\n"
        f"created: {today}\n"
        "tags: [type/insight]\n"
        "status: review\n"
        "confidence: medium\n"
        f"last_reviewed: {today}\n"
        "---\n"
    )
    title = f"# Insight — {week}\n\n"
    out = vault / _INSIGHT_OUTPUT_DIR / f"Insight_{week}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(frontmatter + title + body.strip() + "\n", encoding="utf-8")
    return out


# ── Phase 8: Decision Records ──────────────────────────────────────────────────

def generate_decision_records(
    contradictions: list[ContradictionPair],
    session: Any | None = None,
) -> dict[str, str]:
    """Phase 8: Generate LLM explanation for each contradiction.

    Args:
        contradictions: List of ContradictionPair
        session: Neo4j session (optional)

    Returns:
        Dict mapping "src→tgt" to LLM-generated rationale
    """
    from . import llm

    records = {}

    template = (_PROMPTS_DIR / "contradiction_rationale.txt").read_text(encoding="utf-8")

    for pair in contradictions[:10]:  # Limit to avoid excessive LLM calls
        try:
            rationale = llm.complete(
                template.format(
                    src=pair.src,
                    tgt=pair.tgt,
                    existing_rationale=pair.rationale,
                )
            ).strip()
            records[f"{pair.src} → {pair.tgt}"] = rationale
        except Exception:
            continue

    return records


def save_decision_records(
    records: dict[str, str],
    week: str,
    vault: Path,
) -> Path:
    """Save decision records markdown file.

    Args:
        records: Dict mapping contradiction to rationale
        week: Week string (e.g., "2026-W22")
        vault: Vault path

    Returns:
        Path to created file
    """
    today = date.today().isoformat()
    frontmatter = (
        "---\n"
        f"created: {today}\n"
        "tags: [type/decision]\n"
        "status: reference\n"
        "---\n"
    )

    lines = [
        frontmatter,
        f"# Decision Records — {week}\n",
        "_Explanations for detected contradictions_\n",
    ]

    for pair, rationale in records.items():
        lines.append(f"## {pair}\n")
        lines.append(f"{rationale}\n")

    out = vault / _INSIGHT_OUTPUT_DIR / f"Decisions_{week}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    return out
