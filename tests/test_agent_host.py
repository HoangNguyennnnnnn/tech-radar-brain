"""Test nhận diện MCP client / delegate ingest."""

from __future__ import annotations

from types import SimpleNamespace

from secondbrain import agent_host


def test_mcp_client_from_env(monkeypatch):
    monkeypatch.setenv("SB_MCP_CLIENT", "cursor")
    assert agent_host.mcp_client() == "cursor"


def test_should_delegate_when_mcp_client_set(monkeypatch):
    monkeypatch.setenv("SB_MCP_CLIENT", "claude-code")
    assert agent_host.should_delegate_to_agent() is True


def test_should_delegate_legacy_antigravity_in_mcp(monkeypatch):
    import secondbrain.config as cfg

    monkeypatch.setenv("SB_MCP_SERVER", "1")
    monkeypatch.delenv("SB_MCP_CLIENT", raising=False)
    monkeypatch.setattr(cfg, "get_settings", lambda: SimpleNamespace(llm_model="antigravity"))
    assert agent_host.should_delegate_to_agent() is True


def test_no_delegate_on_cli(monkeypatch):
    import secondbrain.config as cfg

    monkeypatch.delenv("SB_MCP_SERVER", raising=False)
    monkeypatch.delenv("SB_MCP_CLIENT", raising=False)
    monkeypatch.setattr(cfg, "get_settings", lambda: SimpleNamespace(llm_model="antigravity"))
    assert agent_host.should_delegate_to_agent() is False
