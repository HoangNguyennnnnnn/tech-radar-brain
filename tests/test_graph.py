"""Test graph.py — unit tests bằng mock Neo4j session (không cần container chạy).

Để chạy integration tests thật:
    docker compose up -d neo4j
    uv run pytest -m integration
"""

from __future__ import annotations

from pathlib import Path
from unittest.mock import MagicMock

import pytest
from secondbrain import graph, vault_io
from secondbrain.extract import Triple

NOTE_MD = """\
---
created: 2026-05-28
tags: [type/concept]
status: draft
confidence: low
last_reviewed: 2026-05-28
---
Test note body.
"""


def _note(tmp_path: Path) -> vault_io.Note:
    p = tmp_path / "test.md"
    p.write_text(NOTE_MD, encoding="utf-8")
    return vault_io.load_note(p)


def _valid_triple() -> Triple:
    return Triple("RAG", "Concept", "RELATES_TO", "Vector Embedding", "Concept", "uses vectors")


def _invalid_triple() -> Triple:
    return Triple("X", "BadType", "RELATES_TO", "Y", "Concept")


# ── ensure_constraints ───────────────────────────────────────────────────

def test_ensure_constraints_calls_session_run(tmp_path: Path):
    session = MagicMock()
    graph.ensure_constraints(session)
    # Phase 9C: 8 ALLOWED_NODE_TYPES + Note + Community + Chunk = 11 constraints
    assert session.run.call_count == 11


# ── upsert_note ──────────────────────────────────────────────────────────

def test_upsert_note_calls_merge(tmp_path: Path):
    session = MagicMock()
    note = _note(tmp_path)
    graph.upsert_note(session, note)
    session.run.assert_called_once()
    cypher = session.run.call_args[0][0]
    assert "MERGE" in cypher
    assert "Note" in cypher


# ── upsert_links (Phase 20 — wikilink graph) ──────────────────────────────

def test_upsert_links_creates_edge_per_wikilink(tmp_path: Path):
    session = MagicMock()
    p = tmp_path / "src.md"
    p.write_text(
        "---\ncreated: 2026-05-29\ntags: [type/learning]\nstatus: draft\n"
        "confidence: low\n---\n# Src\n\nXem [[Note A]] và [[Note B]].",
        encoding="utf-8",
    )
    note = vault_io.load_note(p)
    count = graph.upsert_links(session, note)
    assert count == 2
    assert session.run.call_count == 2
    cypher = session.run.call_args[0][0]
    assert "LINKS_TO" in cypher


def test_upsert_links_skips_self_and_empty(tmp_path: Path):
    session = MagicMock()
    p = tmp_path / "Src.md"
    p.write_text(
        "---\ncreated: 2026-05-29\ntags: [type/learning]\nstatus: draft\n"
        "confidence: low\n---\n# Src\n\nTự trỏ [[Src]] và [[Khac]].",
        encoding="utf-8",
    )
    note = vault_io.load_note(p)
    count = graph.upsert_links(session, note)
    # [[Src]] = chính nó → bỏ; chỉ còn [[Khac]]
    assert count == 1


# ── upsert_triple ────────────────────────────────────────────────────────

def test_upsert_triple_valid_calls_4_run(tmp_path: Path):
    session = MagicMock()
    t = _valid_triple()
    graph.upsert_triple(session, t, "MyNote")
    # subject MERGE + object MERGE + relationship MERGE + MENTIONS = 4
    assert session.run.call_count == 4


def test_upsert_triple_invalid_skips(tmp_path: Path):
    session = MagicMock()
    graph.upsert_triple(session, _invalid_triple(), "MyNote")
    session.run.assert_not_called()


def test_upsert_triple_cypher_uses_correct_labels(tmp_path: Path):
    session = MagicMock()
    t = Triple("GraphRAG", "Concept", "DERIVED_FROM", "Symphony", "Project", "")
    graph.upsert_triple(session, t, "MyNote")
    all_cyphers = " ".join(str(c) for c in session.run.call_args_list)
    assert "Concept" in all_cyphers
    assert "Project" in all_cyphers
    assert "DERIVED_FROM" in all_cyphers


# ── node_count / rel_count ───────────────────────────────────────────────

def test_node_count_returns_integer():
    session = MagicMock()
    session.run.return_value.single.return_value = {"c": 7}
    assert graph.node_count(session) == 7


def test_rel_count_returns_zero_on_empty():
    session = MagicMock()
    session.run.return_value.single.return_value = None
    assert graph.rel_count(session) == 0


# ── Phase 16B: conflict detection ────────────────────────────────────────

def test_find_similar_entities_above_threshold(monkeypatch):
    session = MagicMock()
    session.run.return_value.data.return_value = [{"name": "RAG System"}, {"name": "Caching"}]

    # Mock embeddings: "RAG" gần "RAG System", xa "Caching"
    def fake_embed(text: str):
        if "RAG" in text:
            return [1.0, 0.0, 0.0]
        return [0.0, 1.0, 0.0]

    monkeypatch.setattr("secondbrain.embeddings.embed", fake_embed)
    result = graph.find_similar_entities(session, "RAG", threshold=0.85)
    names = [r["name"] for r in result]
    assert "RAG System" in names
    assert "Caching" not in names


def test_detect_insert_conflicts_dedups(monkeypatch):
    session = MagicMock()
    session.run.return_value.data.return_value = [{"name": "RAG System"}]

    monkeypatch.setattr("secondbrain.embeddings.embed", lambda t: [1.0, 0.0])
    conflicts = graph.detect_insert_conflicts(session, ["RAG", "RAG"], threshold=0.5)
    # "RAG" xuất hiện 2 lần nhưng chỉ check 1 lần (dedup)
    assert all(c["new"] == "RAG" for c in conflicts)


def test_find_similar_entities_empty_when_no_existing():
    session = MagicMock()
    session.run.return_value.data.return_value = []
    assert graph.find_similar_entities(session, "Anything", threshold=0.85) == []


# ── integration marker (skipped unless -m integration) ───────────────────

@pytest.mark.integration
def test_neo4j_roundtrip(tmp_path: Path):
    """Thật sự kết nối Neo4j. Cần: docker compose up -d neo4j"""
    with graph.get_session() as session:
        graph.ensure_constraints(session)
        note = _note(tmp_path)
        graph.upsert_note(session, note)
        t = _valid_triple()
        graph.upsert_triple(session, t, note.title)
        count = graph.node_count(session)
        assert count >= 2  # RAG + Vector Embedding
