"""Tests cho Phase 14 — Dynamic Weighted PageRank (query.py)."""

from __future__ import annotations

from unittest.mock import MagicMock, patch

from secondbrain.query import (
    SearchResult,
    _cosine_sim,
    _find_seed_nodes,
    _local_search,
    classify_query,
)

# ── _cosine_sim ───────────────────────────────────────────────────────────────

def test_cosine_sim_identical():
    v = [1.0, 0.0, 0.5]
    assert abs(_cosine_sim(v, v) - 1.0) < 1e-6


def test_cosine_sim_empty_returns_zero():
    assert _cosine_sim([], [1.0, 2.0]) == 0.0


# ── _find_seed_nodes ──────────────────────────────────────────────────────────

def test_find_seed_nodes_returns_scored_list():
    session = MagicMock()
    session.run.return_value.data.return_value = [
        {"node_id": "1", "name": "RAG", "match_count": 2},
        {"node_id": "2", "name": "Vector Embedding", "match_count": 1},
    ]
    seeds = _find_seed_nodes("RAG retrieval", session, top_k=5)
    assert len(seeds) == 2
    # RAG có match_count=2, score=1.0 (normalized)
    rag_seed = next(s for s in seeds if s["name"] == "RAG")
    assert rag_seed["initial_score"] == 1.0
    # Vector Embedding có match_count=1, score=0.5
    emb_seed = next(s for s in seeds if s["name"] == "Vector Embedding")
    assert emb_seed["initial_score"] == 0.5


def test_find_seed_nodes_empty_on_no_terms():
    session = MagicMock()
    seeds = _find_seed_nodes("tôi đã gì", session)  # all stop words
    assert seeds == []
    session.run.assert_not_called()


# ── classify_query ────────────────────────────────────────────────────────────

def test_classify_multi_hop():
    assert classify_query("Tại sao chọn Neo4j dẫn đến thiết kế này?") == "multi_hop"


def test_classify_community():
    assert classify_query("Tuần này có chủ đề gì mới?") == "community"


def test_classify_global():
    assert classify_query("Kiến trúc tổng thể của hệ thống là gì?") == "global"


def test_classify_local_default():
    assert classify_query("RAG là gì?") == "local"


# ── _local_search with use_pagerank ──────────────────────────────────────────

def test_local_search_falls_back_to_standard_when_pagerank_disabled():
    """use_pagerank=False phải dùng đường cũ (không gọi networkx)."""
    session = MagicMock()
    session.run.return_value.data.return_value = []

    # use_pagerank=False → _find_seed_nodes KHÔNG được gọi
    with patch("secondbrain.query._find_seed_nodes") as mock_seeds:
        ctx, sources = _local_search("test query", session, use_pagerank=False)
        mock_seeds.assert_not_called()

    assert ctx == ""
    assert sources == []


def test_local_search_uses_pagerank_when_enabled():
    """use_pagerank=True → gọi _local_search_pagerank."""
    session = MagicMock()

    with patch("secondbrain.query._local_search_pagerank") as mock_pr:
        mock_pr.return_value = ("PageRank context", ["note1.md"])
        ctx, sources = _local_search("test query", session, use_pagerank=True)
        mock_pr.assert_called_once()

    assert "PageRank" in ctx
    assert "note1.md" in sources


# ── SearchResult dataclass ────────────────────────────────────────────────────

def test_search_result_defaults():
    r = SearchResult(content="test", source_note="note.md", score=0.8)
    assert r.pagerank_score == 0.0
    assert r.seed_distance == 0
    assert r.provenance_path == []
