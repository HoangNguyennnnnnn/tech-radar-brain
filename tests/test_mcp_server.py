"""Test MCP Server — pivot LLM-Wiki surface."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from secondbrain.mcp_server import MCPRequest, MCPResponse, MCPServer


class TestMCPResponse:
    def test_response_to_json(self):
        data = json.loads(MCPResponse(result={"key": "value"}, id=1).to_json())
        assert data["jsonrpc"] == "2.0"
        assert data["result"] == {"key": "value"}
        assert data["id"] == 1
        assert data["error"] is None

    def test_error_response_to_json(self):
        data = json.loads(MCPResponse(error={"code": -32601, "message": "x"}, id=2).to_json())
        assert data["error"]["code"] == -32601
        assert data["result"] is None


class TestMCPServer:
    @pytest.fixture
    def server(self, tmp_path: Path):
        return MCPServer(vault_path=tmp_path)

    def test_read_brain_returns_dict(self, server):
        result = server.read_brain("AI orchestration")
        assert isinstance(result, dict)
        assert "context" in result and "entities" in result and "found" in result

    def test_read_brain_finds_note_by_content(self, server, monkeypatch):
        inbox = server.vault_path / "00_Inbox"
        inbox.mkdir(parents=True, exist_ok=True)
        (inbox / "2026-05-29_Tim_hieu.md").write_text(
            "---\ntags: [type/learning]\nstatus: draft\nconfidence: low\n---\n"
            "# Tim hieu\n\nGraphRAG là kỹ thuật retrieval augmented generation trên graph.",
            encoding="utf-8",
        )
        import secondbrain.embeddings as emb

        def _boom(*a, **k):
            raise RuntimeError("no model")

        monkeypatch.setattr(emb, "embed", _boom)
        result = server.read_brain("GraphRAG retrieval")
        assert result["found"] is True
        assert any("GraphRAG" in c for c in result["context"])

    def test_reflect_to_brain_create_then_update(self, server):
        path = "vault/00_Inbox/test.md"
        res = server.reflect_to_brain("content", note_path=path)
        assert res["path"].replace("\\", "/") == path
        assert res["status"] == "created"
        res = server.reflect_to_brain("updated", note_path=path)
        assert res["status"] == "updated"

    def test_save_learning_injects_wikilinks(self, server, monkeypatch):
        from types import SimpleNamespace

        def mk(t, s):
            return SimpleNamespace(note=SimpleNamespace(title=t), strength=s, similarity=0.9)

        def fake_find_related(note, vault):
            return [mk("GraphRAG", "strong"), mk("Lan man", "weak")]

        import secondbrain.linking as lk

        monkeypatch.setattr(lk, "find_related", fake_find_related)
        res = server.save_learning(question="RAG là gì?", answer="Retrieval.", tags=["domain/ai"])
        # Guardrail: LLM ghi vào _Wiki/, KHÔNG vào lớp raw 00_Inbox.
        assert res["path"].startswith("_Wiki/")
        content = (server.vault_path / res["path"]).read_text(encoding="utf-8")
        assert "## Liên quan" in content
        assert "[[GraphRAG]]" in content
        assert "[[Lan man]]" not in content
        assert res["linked_to"] == ["GraphRAG"]

    def test_reflect_to_brain_rejects_path_outside_vault(self, server):
        res = server.reflect_to_brain("evil", note_path="../../escape.md")
        assert res["status"] == "rejected"
        assert not (server.vault_path.parent.parent / "escape.md").exists()

    def test_wiki_ingest_delegates_under_antigravity(self, server, monkeypatch):
        # SB_LLM_MODEL=antigravity → KHÔNG gọi litellm; giao việc + trả nội dung nguồn cho agent.
        from types import SimpleNamespace

        inbox = server.vault_path / "00_Inbox"
        inbox.mkdir(parents=True, exist_ok=True)
        (inbox / "src.md").write_text(
            "---\ntags: []\n---\n# Src\n\nNội dung nguồn cần tổng hợp.", encoding="utf-8"
        )
        import secondbrain.config as cfg

        monkeypatch.setattr(cfg, "get_settings", lambda: SimpleNamespace(llm_model="antigravity"))
        res = server.wiki_ingest("00_Inbox/src.md")
        assert res["action"] == "delegate_to_agent"
        assert "wiki_save" in res["message"]
        assert "Nội dung nguồn cần tổng hợp" in res["source_content"]

    def test_list_notes_returns_dict(self, server):
        result = server.list_notes("00_Inbox")
        assert isinstance(result, dict)
        assert "folder" in result and "notes" in result

    def test_wiki_lint_returns_dict(self, server):
        result = server.wiki_lint()
        assert isinstance(result, dict)
        assert "total_pages" in result and "orphans" in result

    def test_wiki_query_returns_dict(self, server):
        result = server.wiki_query("graphrag")
        assert isinstance(result, dict)
        assert "found" in result and "pages" in result

    def test_read_brain_injects_persona(self, server):
        """'AI của [Tên]': _Persona.md được tiêm lên đầu context của read_brain."""
        meta = server.vault_path / "_Wiki" / "_meta"      # persona ở _meta (tách system file)
        meta.mkdir(parents=True, exist_ok=True)
        (meta / "_Persona.md").write_text(
            "---\ntype: persona\n---\n# Hồ sơ\n\nƯu tiên đơn giản, kiểm chứng bằng số liệu.",
            encoding="utf-8",
        )
        result = server.read_brain("bất kỳ")
        assert result["found"] is True
        assert any("persona" in c.lower() or "Hồ sơ" in c for c in result["context"])


class TestMCPRequestHandling:
    @pytest.fixture
    def server(self, tmp_path: Path):
        return MCPServer(vault_path=tmp_path)

    def test_tools_list(self, server):
        req = MCPRequest(jsonrpc="2.0", method="tools/list", params={}, id=1)
        resp = server.handle_request(req)
        names = {t["name"] for t in resp.result["tools"]}
        assert {"read_brain", "save_learning", "wiki_ingest", "wiki_lint"} <= names

    def test_tools_call_read_brain(self, server):
        req = MCPRequest(
            jsonrpc="2.0", method="tools/call",
            params={"name": "read_brain", "arguments": {"query": "x"}}, id=2,
        )
        resp = server.handle_request(req)
        assert resp.error is None
        assert "content" in resp.result

    def test_handle_unknown_method(self, server):
        req = MCPRequest(jsonrpc="2.0", method="nope", params={}, id=3)
        resp = server.handle_request(req)
        assert resp.error["code"] == -32601

    def test_handle_unknown_tool(self, server):
        req = MCPRequest(
            jsonrpc="2.0", method="tools/call",
            params={"name": "ghost", "arguments": {}}, id=4,
        )
        resp = server.handle_request(req)
        assert resp.error["code"] == -32601

    def test_legacy_read_brain(self, server):
        req = MCPRequest(jsonrpc="2.0", method="read_brain", params={"query": "x"}, id=5)
        resp = server.handle_request(req)
        assert resp.error is None and resp.id == 5

    def test_notification_returns_no_response(self, server):
        # notifications/initialized (KHÔNG id) → không trả response, KHÔNG sập
        notif = '{"jsonrpc":"2.0","method":"notifications/initialized"}'
        assert server._process_line(notif) is None

    def test_handshake_initialize_notification_then_tools_list(self, server):
        # Regression EOF: sau initialize + notification, tools/list vẫn phải trả đủ tool.
        init = '{"jsonrpc":"2.0","method":"initialize","params":{},"id":1}'
        notif = '{"jsonrpc":"2.0","method":"notifications/initialized"}'
        tools = '{"jsonrpc":"2.0","method":"tools/list","id":2}'
        assert server._process_line(init)
        assert server._process_line(notif) is None
        data = json.loads(server._process_line(tools))
        assert data["id"] == 2 and len(data["result"]["tools"]) == 9

    def test_process_line_missing_params_no_crash(self, server):
        # thiếu params/jsonrpc không được TypeError (trước đây MCPRequest(**) sập)
        out = server._process_line('{"method":"tools/list","id":3}')
        assert out is not None and json.loads(out)["id"] == 3


class TestMCPProtocol:
    def test_json_rpc_version(self):
        assert json.loads(MCPResponse(result="t", id=1).to_json())["jsonrpc"] == "2.0"

    def test_request_response_id_matching(self, tmp_path: Path):
        # vault_path=tmp_path: KHÔNG để test ghi log "query" vào vault THẬT (test isolation).
        for tid in [1, "string_id", "uuid-1234"]:
            req = MCPRequest(jsonrpc="2.0", method="read_brain", params={"query": "t"}, id=tid)
            assert MCPServer(vault_path=tmp_path).handle_request(req).id == tid
