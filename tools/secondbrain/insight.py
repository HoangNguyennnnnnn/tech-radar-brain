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


# ── Phase 11B: Contradiction Resolution Agent ─────────────────────────────────

_RECONCILIATION_PROMPT = """Two notes in the knowledge base appear to CONTRADICT each other.

Note A: {title_a}
{body_a}

Note B: {title_b}
{body_b}

Please write a short "Reconciliation Note" (3-5 sentences) that:
1. Acknowledges both perspectives are valid in different contexts
2. Explains WHEN each view applies (context-dependent)
3. Suggests how to resolve or live with this contradiction
4. Links both notes as complementary, not conflicting

Write in Vietnamese. Be concrete and actionable.
"""


def resolve_contradiction(
    note_a: Note,
    note_b: Note,
    session: Any,
    vault: Path,
    dry_run: bool = False,
) -> str | None:
    """Phase 11B: LLM sinh Reconciliation Note cho một cặp mâu thuẫn.

    Lưu note vào vault/00_Inbox/ với tag status/needs-resolution.
    Trả về path của note đã tạo, hoặc None nếu dry_run.
    """
    from . import llm

    prompt = _RECONCILIATION_PROMPT.format(
        title_a=note_a.title,
        body_a=note_a.body[:800],
        title_b=note_b.title,
        body_b=note_b.body[:800],
    )
    reconciliation_text = llm.complete(prompt).strip()

    if dry_run:
        return reconciliation_text

    # Tạo note trong 00_Inbox
    today = date.today().isoformat()
    frontmatter_str = (
        "---\n"
        f"created: {today}\n"
        f"tags: [type/reconciliation, status/needs-resolution]\n"
        "status: review\n"
        "confidence: low\n"
        f"related: [\"[[{note_a.title}]]\", \"[[{note_b.title}]]\"]\n"
        "---\n"
    )
    title_line = f"# Reconciliation: {note_a.title} vs {note_b.title}\n\n"
    safe_name = f"Reconciliation_{note_a.title[:20]}_{note_b.title[:20]}".replace(" ", "_")
    out = vault / "00_Inbox" / f"{safe_name}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(frontmatter_str + title_line + reconciliation_text + "\n", encoding="utf-8")
    return str(out)


def resolve_all_contradictions(
    vault: Path,
    session: Any,
    dry_run: bool = False,
    max_pairs: int = 5,
) -> list[str]:
    """Phase 11B: Resolve tất cả cặp CONTRADICTS trong graph.

    Returns list of created reconciliation note paths.
    """
    pairs = list_existing_contradictions(session)
    results: list[str] = []
    notes_by_title = {n.title: n for n in iter_notes(vault)}

    for pair in pairs[:max_pairs]:
        note_a = notes_by_title.get(pair.src)
        note_b = notes_by_title.get(pair.tgt)
        if not note_a or not note_b:
            continue
        out = resolve_contradiction(note_a, note_b, session, vault, dry_run=dry_run)
        if out:
            results.append(out)
    return results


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
