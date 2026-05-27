"""Phase 2 — Gợi ý và áp dụng tag tự động.

Pipeline: đọc note → lấy tag-set vault → LLM gợi ý → (tuỳ chọn) ghi lại frontmatter.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from .vault_io import Note, iter_notes

_PROMPTS_DIR = Path(__file__).parent.parent / "prompts"


@dataclass
class TagSuggestion:
    tag: str
    reason: str


def collect_tags(vault: Path) -> list[str]:
    """Tập hợp mọi tag duy nhất đang dùng trong vault."""
    tags: set[str] = set()
    for note in iter_notes(vault):
        tags.update(note.tags)
    return sorted(tags)


def suggest_tags(note: Note, existing_tags: list[str]) -> list[TagSuggestion]:
    """Hỏi LLM gợi ý 3-5 tag cho note dựa trên tag-set của vault."""
    from . import llm

    template = (_PROMPTS_DIR / "tag_suggest.txt").read_text(encoding="utf-8")
    tag_list = "\n".join(f"- {t}" for t in existing_tags) if existing_tags else "(chưa có tag nào)"
    prompt = template.format(
        tag_list=tag_list,
        title=note.title,
        body=note.body[:2000],
    )
    return _parse_json_suggestions(llm.complete(prompt))


def apply_tags(note: Note, new_tags: list[str]) -> None:
    """Merge new_tags vào frontmatter của note trên disk."""
    import frontmatter as fm

    post = fm.load(str(note.path))
    existing: set[str] = set(post.metadata.get("tags") or [])
    post["tags"] = sorted(existing | set(new_tags))
    note.path.write_text(fm.dumps(post), encoding="utf-8")


# ── helpers ────────────────────────────────────────────────────────────────────

def _parse_json_suggestions(raw: str) -> list[TagSuggestion]:
    """Parse JSON array từ LLM, chịu đựng markdown code fence và text thừa."""
    match = re.search(r"\[.*\]", raw, re.DOTALL)
    if not match:
        return []
    try:
        items = json.loads(match.group())
        return [
            TagSuggestion(tag=str(item["tag"]), reason=str(item.get("reason", "")))
            for item in items
            if isinstance(item, dict) and "tag" in item
        ]
    except (json.JSONDecodeError, KeyError, TypeError):
        return []
