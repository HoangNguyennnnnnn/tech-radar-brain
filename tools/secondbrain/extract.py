"""Phase 3 — Trích semantic triples từ note dùng LLM.

LLM đọc note → JSON array of triples → validate schema → list[Triple].
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from .vault_io import Note

_PROMPTS_DIR = Path(__file__).parent.parent / "prompts"

ALLOWED_NODE_TYPES: frozenset[str] = frozenset({"Concept", "Project", "Person", "Event", "Idea"})
ALLOWED_REL_TYPES: frozenset[str] = frozenset(
    {"RELATES_TO", "DERIVED_FROM", "CONTRADICTS", "SUPPORTS"}
)


@dataclass
class Triple:
    subject: str
    subject_type: str
    relation: str
    object_: str          # "object" là built-in Python
    object_type: str
    description: str = ""

    def __post_init__(self) -> None:
        self.subject = self.subject.strip()
        self.object_ = self.object_.strip()
        # normalize: "concept" → "Concept", "CONCEPT" → "Concept"
        self.subject_type = self.subject_type.strip().capitalize()
        self.object_type = self.object_type.strip().capitalize()
        self.relation = self.relation.strip().upper().replace(" ", "_").replace("-", "_")

    @property
    def is_valid(self) -> bool:
        return (
            bool(self.subject)
            and bool(self.object_)
            and self.subject_type in ALLOWED_NODE_TYPES
            and self.object_type in ALLOWED_NODE_TYPES
            and self.relation in ALLOWED_REL_TYPES
        )


def extract_triples(note: Note) -> list[Triple]:
    """Trích triples từ note bằng LLM. Chỉ trả về triple hợp lệ."""
    return [t for t in _run_llm(note) if t.is_valid]


def preview_triples(note: Note) -> list[Triple]:
    """Như extract_triples nhưng giữ cả triple không hợp lệ (dùng cho --dry-run)."""
    return _run_llm(note)


def _run_llm(note: Note) -> list[Triple]:
    from . import llm

    template = (_PROMPTS_DIR / "extract_triples.txt").read_text(encoding="utf-8")
    raw = llm.complete(template.format(title=note.title, body=note.body[:3000]))
    return _parse(raw)


def _parse(raw: str) -> list[Triple]:
    match = re.search(r"\[.*\]", raw, re.DOTALL)
    if not match:
        return []
    try:
        items = json.loads(match.group())
    except json.JSONDecodeError:
        return []

    result: list[Triple] = []
    for item in items:
        if not isinstance(item, dict):
            continue
        try:
            result.append(
                Triple(
                    subject=str(item.get("subject", "")),
                    subject_type=str(item.get("subject_type", "Concept")),
                    relation=str(item.get("relation", "RELATES_TO")),
                    object_=str(item.get("object", "")),
                    object_type=str(item.get("object_type", "Concept")),
                    description=str(item.get("description", "")),
                )
            )
        except (TypeError, AttributeError):
            continue
    return result
