"""Test extract.py — unit tests không cần LLM hay Neo4j."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import patch

from secondbrain import vault_io
from secondbrain.extract import (
    ALLOWED_NODE_TYPES,
    ALLOWED_REL_TYPES,
    Triple,
    _parse,
    extract_triples,
    preview_triples,
)

NOTE_MD = """\
---
created: 2026-05-28
tags: [type/concept, domain/ai-retrieval]
status: evergreen
confidence: high
last_reviewed: 2026-05-28
---
RAG dùng Vector Embedding để truy hồi đoạn văn liên quan cho LLM.
GraphRAG mở rộng RAG bằng Knowledge Graph.
"""

VALID_JSON = """[
  {"subject": "RAG", "subject_type": "Concept", "relation": "RELATES_TO",
   "object": "Vector Embedding", "object_type": "Concept", "description": "dùng embedding"},
  {"subject": "GraphRAG", "subject_type": "Concept", "relation": "DERIVED_FROM",
   "object": "RAG", "object_type": "Concept", "description": "mở rộng RAG"}
]"""

INVALID_TYPE_JSON = """[
  {"subject": "X", "subject_type": "Unknown", "relation": "RELATES_TO",
   "object": "Y", "object_type": "Concept", "description": ""}
]"""

FENCED_JSON = f"```json\n{VALID_JSON}\n```"


def _note(tmp_path: Path) -> vault_io.Note:
    p = tmp_path / "note.md"
    p.write_text(NOTE_MD, encoding="utf-8")
    return vault_io.load_note(p)


# ── Triple dataclass ────────────────────────────────────────────────────────

def test_triple_post_init_normalizes_types():
    t = Triple("rag", "concept", "relates_to", "emb", "CONCEPT")
    assert t.subject_type == "Concept"
    assert t.object_type == "Concept"
    assert t.relation == "RELATES_TO"


def test_triple_is_valid_true():
    t = Triple("RAG", "Concept", "RELATES_TO", "VectorDB", "Concept")
    assert t.is_valid


def test_triple_is_valid_false_bad_type():
    t = Triple("RAG", "Unknown", "RELATES_TO", "VectorDB", "Concept")
    assert not t.is_valid


def test_triple_is_valid_false_bad_relation():
    t = Triple("RAG", "Concept", "KNOWS", "VectorDB", "Concept")
    assert not t.is_valid


def test_triple_is_valid_false_empty_subject():
    t = Triple("", "Concept", "RELATES_TO", "VectorDB", "Concept")
    assert not t.is_valid


# ── _parse ─────────────────────────────────────────────────────────────────

def test_parse_valid_json():
    triples = _parse(VALID_JSON)
    assert len(triples) == 2
    assert triples[0].subject == "RAG"
    assert triples[1].relation == "DERIVED_FROM"


def test_parse_fenced_json():
    triples = _parse(FENCED_JSON)
    assert len(triples) == 2


def test_parse_returns_empty_on_junk():
    assert _parse("không phải JSON") == []
    assert _parse("[]") == []  # empty array


def test_parse_invalid_type_still_parses():
    triples = _parse(INVALID_TYPE_JSON)
    assert len(triples) == 1
    assert not triples[0].is_valid  # parsed but invalid


# ── extract_triples / preview_triples ─────────────────────────────────────

def test_extract_triples_filters_invalid(tmp_path: Path):
    # use INVALID_TYPE_JSON only → expect 0 results from extract_triples
    with patch("secondbrain.llm.complete", return_value=INVALID_TYPE_JSON):
        result = extract_triples(_note(tmp_path))
    assert result == []  # invalid type filtered out


def test_extract_triples_keeps_valid(tmp_path: Path):
    with patch("secondbrain.llm.complete", return_value=VALID_JSON):
        result = extract_triples(_note(tmp_path))
    assert len(result) == 2
    assert all(t.is_valid for t in result)


def test_preview_triples_keeps_invalid(tmp_path: Path):
    with patch("secondbrain.llm.complete", return_value=INVALID_TYPE_JSON):
        result = preview_triples(_note(tmp_path))
    assert len(result) == 1
    assert not result[0].is_valid


# ── allowed sets sanity ───────────────────────────────────────────────────

def test_allowed_sets_not_empty():
    # Phase 9C: ALLOWED_NODE_TYPES mở rộng (5 entity + 3 NodeRAG = 8)
    assert len(ALLOWED_NODE_TYPES) == 8
    # Phase 9C: ALLOWED_REL_TYPES mở rộng (4 semantic + 4 structural = 8)
    assert len(ALLOWED_REL_TYPES) == 8
    assert "Concept" in ALLOWED_NODE_TYPES
    assert "RELATES_TO" in ALLOWED_REL_TYPES
    # Entity types (dùng trong Triple.is_valid) vẫn là 5
    from secondbrain.extract import ENTITY_NODE_TYPES, SEMANTIC_REL_TYPES
    assert len(ENTITY_NODE_TYPES) == 5
    assert len(SEMANTIC_REL_TYPES) == 4
