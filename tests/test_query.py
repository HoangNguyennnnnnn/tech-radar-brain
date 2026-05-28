"""Test query.py — unit tests với mock session + mock LLM."""

from __future__ import annotations

from unittest.mock import MagicMock, patch

from secondbrain.query import _global_search, _local_search, _search_terms, ask

# ── _search_terms ─────────────────────────────────────────────────────────

def test_search_terms_filters_stop_words():
    terms = _search_terms("tôi đã học gì về AI Orchestration")
    assert "tôi" not in terms
    assert "đã" not in terms
    assert "AI" in terms or "Orchestration" in terms


def test_search_terms_limits_to_12():
    q = " ".join(f"word{i}" for i in range(20))
    assert len(_search_terms(q)) <= 12


def test_search_terms_empty_question():
    assert _search_terms("") == []


# ── _local_search ─────────────────────────────────────────────────────────

def test_local_search_returns_empty_when_no_entities():
    session = MagicMock()
    session.run.return_value.data.return_value = []
    ctx, sources = _local_search("AI Orchestration security", session)
    assert ctx == ""
    assert sources == []


def test_local_search_formats_triples():
    session = MagicMock()
    # First call: entity lookup
    entity_data = [{"name": "AI Orchestration", "type": "Concept", "desc": "điều phối agent"}]
    # Second call: chunk lookup (Phase 9C — empty)
    chunk_data: list = []
    # Third call: neighborhood
    neighbor_data = [
        {"src": "AI Orchestration", "rel": "RELATES_TO", "tgt": "Prompt Injection",
         "tgt_desc": "rủi ro bảo mật", "note_ref": "AI_Orchestration.md"}
    ]
    session.run.return_value.data.side_effect = [entity_data, chunk_data, neighbor_data]

    ctx, sources = _local_search("AI Orchestration security", session)
    assert "AI Orchestration" in ctx
    assert "RELATES_TO" in ctx
    assert "AI_Orchestration.md" in sources


# ── _global_search ────────────────────────────────────────────────────────

def test_global_search_returns_empty_when_no_communities():
    session = MagicMock()
    session.run.return_value.data.return_value = []
    assert _global_search("anything", session) == ""


def test_global_search_filters_by_member_overlap():
    session = MagicMock()
    rows = [
        {"s": "AI cluster summary", "m": ["AI Orchestration", "Agent Design"]},
        {"s": "PKM cluster summary", "m": ["PARA Method", "Spaced Repetition"]},
    ]
    session.run.return_value.data.return_value = rows
    result = _global_search("AI Orchestration", session)
    assert "AI cluster summary" in result
    assert "PKM cluster summary" not in result


def test_global_search_fallback_when_no_overlap():
    session = MagicMock()
    rows = [{"s": "summary A", "m": ["X", "Y"]}, {"s": "summary B", "m": ["Z"]}]
    session.run.return_value.data.return_value = rows
    # Question terms won't match any member → returns first 5 summaries as fallback
    result = _global_search("completely unrelated xyz", session)
    assert "summary A" in result


# ── ask ───────────────────────────────────────────────────────────────────

def test_ask_returns_no_graph_message_when_empty():
    session = MagicMock()
    session.run.return_value.data.return_value = []
    result = ask("bất kỳ câu hỏi", session)
    assert "graph build" in result.answer.lower() or "knowledge graph" in result.answer.lower()
    assert result.source_notes == []


def test_ask_calls_llm_when_context_found():
    session = MagicMock()
    entity_data = [{"name": "RAG", "type": "Concept", "desc": "retrieval augmented"}]
    chunk_data: list = []  # Phase 9C chunk query (empty)
    neighbor_data = [
        {"src": "RAG", "rel": "RELATES_TO", "tgt": "Vector Embedding",
         "tgt_desc": "", "note_ref": "RAG.md"}
    ]
    community_data = [{"s": "Nhóm AI retrieval", "m": ["RAG", "Vector Embedding"]}]
    session.run.return_value.data.side_effect = [
        entity_data, chunk_data, neighbor_data, community_data
    ]

    with patch(
        "secondbrain.llm.complete", return_value="RAG sử dụng vector embedding."
    ) as mock_llm:
        result = ask("RAG là gì?", session, use_cache=False)

    mock_llm.assert_called_once()
    assert result.answer == "RAG sử dụng vector embedding."
    assert "RAG.md" in result.source_notes
