"""Test Phase 7 — Hybrid search (BM25 + Vector + Graph)."""

from __future__ import annotations

from unittest.mock import MagicMock

from secondbrain.query import hybrid_search


def test_hybrid_search_returns_dict_structure():
    """hybrid_search returns expected dict keys."""
    session = MagicMock()
    session.run.return_value.data.return_value = []

    result = hybrid_search("test query", session)

    assert isinstance(result, dict)
    assert "bm25_results" in result
    assert "vector_results" in result
    assert "graph_results" in result
    assert "merged" in result


def test_hybrid_search_with_no_matches():
    """hybrid_search gracefully returns empty results."""
    session = MagicMock()
    session.run.return_value.data.return_value = []

    result = hybrid_search("nonexistent query", session)

    assert result["bm25_results"] == []
    assert result["vector_results"] == []
    assert result["graph_results"] == []
    assert result["merged"] == []


def test_hybrid_search_bm25_disabled():
    """hybrid_search can disable BM25 search."""
    session = MagicMock()
    session.run.return_value.data.return_value = []

    result = hybrid_search("test", session, use_bm25=False, use_vector=False, use_graph=False)

    assert result["bm25_results"] == []
    assert result["vector_results"] == []
    assert result["graph_results"] == []


def test_hybrid_search_none_question():
    """hybrid_search handles empty question gracefully."""
    session = MagicMock()

    result = hybrid_search("", session)

    assert isinstance(result, dict)
    # Should return empty results, not crash
