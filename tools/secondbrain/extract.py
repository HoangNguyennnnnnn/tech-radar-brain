"""Phase 3 — Trích semantic triples từ note dùng LLM.
Phase 9C — NodeRAG: mở rộng node/edge types cho heterogeneous graph.

LLM đọc note → JSON array of triples → validate schema → list[Triple].
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from .vault_io import Note

_PROMPTS_DIR = Path(__file__).parent.parent / "prompts"

# Phase 3: entity node types (giữ nguyên cho backward compat)
ENTITY_NODE_TYPES: frozenset[str] = frozenset(
    {"Concept", "Project", "Person", "Event", "Idea"}
)

# Phase 9C: NodeRAG-style heterogeneous node types (superset)
ALLOWED_NODE_TYPES: frozenset[str] = ENTITY_NODE_TYPES | frozenset(
    {
        "Chunk",     # Sub-note section (H2/H3) — Phase 9A
        "Relation",  # Relation-as-node: edge context — Phase 9C
        "Attribute", # Property node: domain, date, confidence — Phase 9C
    }
)

# Phase 3: semantic edge types (giữ nguyên)
SEMANTIC_REL_TYPES: frozenset[str] = frozenset(
    {"RELATES_TO", "DERIVED_FROM", "CONTRADICTS", "SUPPORTS"}
)

# Phase 9C: NodeRAG structural edge types (thêm)
ALLOWED_REL_TYPES: frozenset[str] = SEMANTIC_REL_TYPES | frozenset(
    {
        "HAS_CHUNK",    # Note → Chunk (Phase 9A)
        "HAS_ATTRIBUTE", # Entity → Attribute (Phase 9C)
        "CONTEXT_OF",   # Relation-node → (subject, object) (Phase 9C)
        "INVOLVES",     # HyperEdge Relation → Entity (Phase 10C)
    }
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
        # LLM-extracted triples chỉ dùng entity types + semantic rel types
        # (Chunk/Relation/Attribute và HAS_CHUNK/... được tạo programmatically)
        return (
            bool(self.subject)
            and bool(self.object_)
            and self.subject_type in ENTITY_NODE_TYPES
            and self.object_type in ENTITY_NODE_TYPES
            and self.relation in SEMANTIC_REL_TYPES
        )


@dataclass
class Hyperedge:
    """Phase 10C — HyperGraphRAG: quan hệ n-chiều giữa nhiều entity."""
    name: str            # Tên mô tả (vd: "MCP Bridge Architecture")
    entities: list[str]  # Các entity tham gia (≥ 2)
    context: str = ""    # Mô tả ngữ cảnh

    @property
    def is_valid(self) -> bool:
        return bool(self.name) and len(self.entities) >= 2


def extract_triples(note: Note) -> list[Triple]:
    """Trích triples từ note bằng LLM. Chỉ trả về triple hợp lệ."""
    return [t for t in _run_llm(note) if t.is_valid]


def extract_hyperedges(note: Note) -> list[Hyperedge]:
    """Phase 10C: Trích hyperedge (quan hệ n-chiều) từ note bằng LLM."""
    from . import llm

    template = (_PROMPTS_DIR / "hyperedge_extract.txt").read_text(encoding="utf-8")
    raw = llm.complete(template.format(title=note.title, body=note.body[:3000]))
    return _parse_hyperedges(raw)


def _parse_hyperedges(raw: str) -> list[Hyperedge]:
    match = re.search(r"\[.*\]", raw, re.DOTALL)
    if not match:
        return []
    try:
        items = json.loads(match.group())
    except json.JSONDecodeError:
        return []

    result: list[Hyperedge] = []
    for item in items:
        if not isinstance(item, dict):
            continue
        try:
            he = Hyperedge(
                name=str(item.get("name", "")),
                entities=[str(e) for e in item.get("entities", [])],
                context=str(item.get("context", "")),
            )
            if he.is_valid:
                result.append(he)
        except (TypeError, AttributeError):
            continue
    return result


def preview_triples(note: Note) -> list[Triple]:
    """Như extract_triples nhưng giữ cả triple không hợp lệ (dùng cho --dry-run)."""
    return _run_llm(note)


def _run_llm(note: Note) -> list[Triple]:
    from . import llm
    from .config import get_settings

    body = note.body[:3000]

    # Phase 12: Noise gate — filter chunks trước khi gọi LLM extract
    if get_settings().noise_filter_enabled:
        try:
            from . import vault_io
            from .noise_filter import filter_note_chunks

            chunks = vault_io.extract_chunks(note)
            if chunks:
                kept, _ = filter_note_chunks(note, chunks)
                body = "\n\n".join(c.body for c in kept)[:3000]
        except Exception as e:
            import logging
            logging.getLogger("secondbrain.extract").warning(
                f"Noise filter failed for {note.title}, using full body: {e}"
            )

    template = (_PROMPTS_DIR / "extract_triples.txt").read_text(encoding="utf-8")
    raw = llm.complete(template.format(title=note.title, body=body))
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
