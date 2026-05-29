"""Test MCP Server — Phase 6 integration."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from secondbrain.mcp_server import MCPRequest, MCPResponse, MCPServer


class TestMCPResponse:
    """Test MCP response serialization."""

    def test_response_to_json(self):
        """Verify response serializes to valid JSON-RPC."""
        response = MCPResponse(result={"key": "value"}, id=1)
        data = json.loads(response.to_json())

        assert data["jsonrpc"] == "2.0"
        assert data["result"] == {"key": "value"}
        assert data["id"] == 1
        assert data["error"] is None

    def test_error_response_to_json(self):
        """Verify error response serializes correctly."""
        response = MCPResponse(
            error={"code": -32601, "message": "Method not found"},
            id=2,
        )
        data = json.loads(response.to_json())

        assert data["error"]["code"] == -32601
        assert data["result"] is None


class TestMCPServer:
    """Test MCP Server tool handlers."""

    @pytest.fixture
    def server(self, tmp_path: Path):
        """Create server instance with temp vault."""
        return MCPServer(vault_path=tmp_path)

    def test_read_brain_returns_dict(self, server):
        """read_brain returns expected structure."""
        result = server.read_brain("AI orchestration")
        assert isinstance(result, dict)
        assert "context" in result
        assert "entities" in result
        assert "graph_paths" in result

    def test_read_brain_with_depth(self, server):
        """read_brain accepts depth parameter."""
        result = server.read_brain("concept", depth=2)
        assert result is not None

    def test_save_learning_injects_wikilinks(self, server, monkeypatch):
        """Phase 20: save_learning tự gắn [[wikilink]] tới note liên quan (strong)."""
        from types import SimpleNamespace

        # Mock find_related → 1 match strong + 1 weak
        def fake_find_related(note, vault):
            return [
                SimpleNamespace(
                    note=SimpleNamespace(title="GraphRAG"), strength="strong", similarity=0.9
                ),
                SimpleNamespace(
                    note=SimpleNamespace(title="Lan man"), strength="weak", similarity=0.5
                ),
            ]

        import secondbrain.linking as lk
        monkeypatch.setattr(lk, "find_related", fake_find_related)

        res = server.save_learning(
            question="RAG là gì?", answer="Retrieval augmented generation.", tags=["domain/ai"]
        )
        content = (server.vault_path / res["path"]).read_text(encoding="utf-8")
        assert "## Liên quan" in content
        assert "[[GraphRAG]]" in content      # strong → có
        assert "[[Lan man]]" not in content   # weak → bỏ
        assert res["linked_to"] == ["GraphRAG"]

    def test_read_brain_finds_note_by_content_not_title(self, server, monkeypatch):
        """read_brain phải tìm được note qua NỘI DUNG, không chỉ substring title.

        Đây là regression cho bug cũ: query không khớp title → trả rỗng → web search.
        Dùng keyword fallback (monkeypatch embeddings lỗi) để test nhanh, deterministic.
        """
        inbox = server.vault_path / "00_Inbox"
        inbox.mkdir(parents=True, exist_ok=True)
        (inbox / "2026-05-29_Tim_hieu.md").write_text(
            "---\ntags: [type/learning]\nstatus: draft\nconfidence: low\n---\n"
            "# Tim hieu\n\nGraphRAG là kỹ thuật retrieval augmented generation trên graph.",
            encoding="utf-8",
        )

        # Ép fallback keyword path
        import secondbrain.embeddings as emb

        def _boom(*a, **k):
            raise RuntimeError("no model")

        monkeypatch.setattr(emb, "embed", _boom)

        result = server.read_brain("GraphRAG retrieval")
        assert result["found"] is True
        assert any("GraphRAG" in c for c in result["context"])

    def test_reflect_to_brain_returns_dict(self, server):
        """reflect_to_brain returns expected structure."""
        content = "---\ntags: [type/test]\n---\n# Test\nContent"
        result = server.reflect_to_brain(content)

        assert isinstance(result, dict)
        assert "path" in result
        assert "status" in result

    def test_reflect_to_brain_with_path(self, server):
        """reflect_to_brain can specify note path."""
        path = "vault/00_Inbox/test.md"

        # First call should create
        result = server.reflect_to_brain("content", note_path=path)
        assert result["path"].replace("\\", "/") == path
        assert result["status"] == "created"

        # Second call should update
        result = server.reflect_to_brain("updated content", note_path=path)
        assert result["status"] == "updated"

    def test_search_graph_returns_dict(self, server):
        """search_graph returns expected structure."""
        result = server.search_graph("AI_Orchestration")

        assert isinstance(result, dict)
        assert "entity" in result
        assert "neighbors" in result
        assert "relationships" in result

    def test_list_notes_returns_dict(self, server):
        """list_notes returns expected structure."""
        result = server.list_notes("00_Inbox")

        assert isinstance(result, dict)
        assert "folder" in result
        assert "notes" in result

    def test_get_contradiction_pairs_returns_dict(self, server):
        """get_contradiction_pairs returns expected structure."""
        result = server.get_contradiction_pairs()

        assert isinstance(result, dict)
        assert "pairs" in result
        assert "count" in result


class TestMCPRequestHandling:
    """Test MCP request dispatching."""

    @pytest.fixture
    def server(self, tmp_path: Path):
        """Create server instance with temp vault."""
        return MCPServer(vault_path=tmp_path)

    def test_handle_read_brain_request(self, server):
        """Server handles read_brain request correctly."""
        request = MCPRequest(
            jsonrpc="2.0",
            method="read_brain",
            params={"query": "AI agents", "depth": 1},
            id=1,
        )
        response = server.handle_request(request)

        assert response.error is None
        assert response.result is not None
        assert response.id == 1

    def test_handle_unknown_method(self, server):
        """Server returns error for unknown method."""
        request = MCPRequest(
            jsonrpc="2.0",
            method="unknown_method",
            params={},
            id=2,
        )
        response = server.handle_request(request)

        assert response.error is not None
        assert response.error["code"] == -32601

    def test_handle_reflect_to_brain_request(self, server):
        """Server handles reflect_to_brain request correctly."""
        request = MCPRequest(
            jsonrpc="2.0",
            method="reflect_to_brain",
            params={"content": "# Note\nContent"},
            id=3,
        )
        response = server.handle_request(request)

        assert response.error is None
        assert response.result is not None

    def test_handle_request_with_no_params(self, server):
        """Server handles request without params gracefully."""
        request = MCPRequest(
            jsonrpc="2.0",
            method="get_contradiction_pairs",
            params=None,
            id=4,
        )
        response = server.handle_request(request)

        assert response.error is None
        assert response.result is not None

    def test_handle_exception_in_request(self, server):
        """Server returns error when handler raises exception."""
        # Mock handler that raises
        original_method = server.search_graph
        server.search_graph = lambda entity: (_ for _ in ()).throw(ValueError("Test error"))

        request = MCPRequest(
            jsonrpc="2.0",
            method="search_graph",
            params={"entity": "test"},
            id=5,
        )
        response = server.handle_request(request)

        assert response.error is not None
        assert response.error["code"] == -32603

        # Restore
        server.search_graph = original_method


class TestMCPProtocol:
    """Test MCP protocol compliance."""

    def test_json_rpc_version_is_2_0(self):
        """All responses specify jsonrpc: "2.0"."""
        response = MCPResponse(result="test", id=1)
        data = json.loads(response.to_json())

        assert data["jsonrpc"] == "2.0"

    def test_request_response_id_matching(self):
        """Response ID matches request ID."""
        for test_id in [1, "string_id", "uuid-1234"]:
            request = MCPRequest(
                jsonrpc="2.0",
                method="read_brain",
                params={"query": "test"},
                id=test_id,
            )
            server = MCPServer()
            response = server.handle_request(request)

            assert response.id == test_id

    def test_error_response_structure(self):
        """Error response follows JSON-RPC spec."""
        response = MCPResponse(
            error={"code": -32700, "message": "Parse error"},
            id=123,
        )
        data = json.loads(response.to_json())

        assert "error" in data
        assert "code" in data["error"]
        assert "message" in data["error"]
        assert data["result"] is None  # error response should not have result
