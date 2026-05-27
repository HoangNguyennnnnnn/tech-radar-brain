"""Phase 2 — Sinh và lưu Weekly Digest từ 00_Inbox/.

Luồng: đọc Inbox → LLM tóm tắt → lưu note Weekly_Digest_YYYY-Www.md.
"""

from __future__ import annotations

from datetime import date
from pathlib import Path

from .vault_io import Note, iter_notes

_PROMPTS_DIR = Path(__file__).parent.parent / "prompts"
_INBOX_DIR = "00_Inbox"
_OUTPUT_DIR = "03_Resources"


def load_inbox_notes(vault: Path) -> list[Note]:
    """Lấy tất cả note trong 00_Inbox/. Digest = trạng thái Inbox hiện tại, không lọc theo ngày."""
    inbox = vault / _INBOX_DIR
    if not inbox.is_dir():
        return []
    return list(iter_notes(inbox))


def generate_digest(notes: list[Note], week: str) -> str:
    """Gọi LLM sinh nội dung digest (phần body, không frontmatter)."""
    from . import llm

    template = (_PROMPTS_DIR / "digest_weekly.txt").read_text(encoding="utf-8")
    notes_content = _format_notes(notes)
    return llm.complete(template.format(week=week, notes_content=notes_content))


def save_digest(body: str, week: str, vault: Path) -> Path:
    """Tạo note Weekly_Digest_YYYY-Www.md với YAML frontmatter đầy đủ."""
    today = date.today().isoformat()
    frontmatter = (
        "---\n"
        f"created: {today}\n"
        "tags: [type/digest]\n"
        "status: review\n"
        "confidence: medium\n"
        f"last_reviewed: {today}\n"
        "---\n"
    )
    title = f"# Weekly Digest — {week}\n\n"
    content = frontmatter + title + body.strip() + "\n"

    output_path = vault / _OUTPUT_DIR / f"Weekly_Digest_{week}.md"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(content, encoding="utf-8")
    return output_path


def current_week() -> str:
    y, w, _ = date.today().isocalendar()
    return f"{y}-W{w:02d}"


# ── helpers ────────────────────────────────────────────────────────────────────

def _format_notes(notes: list[Note]) -> str:
    parts = [f"### {n.title}\n{n.body[:1000]}" for n in notes]
    return "\n\n---\n\n".join(parts) if parts else "(Inbox trống)"
