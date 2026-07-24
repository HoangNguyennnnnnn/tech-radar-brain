"""Nhận diện MCP chạy dưới IDE agent — LLM do host lo, không đốt API key trong .env.

Mỗi client (Cursor, Claude Code, Antigravity…) đặt ``SB_MCP_CLIENT`` trong config MCP.
CLI ``sb wiki ingest`` / web worker KHÔNG set biến này → dùng ``SB_LLM_*`` + litellm.
"""

from __future__ import annotations

import os

# Pseudo-model trong .env (legacy Antigravity) — chỉ delegate khi đang chạy sb-mcp.
AGENT_HOSTED_LLM_MODELS = frozenset({
    "antigravity", "cursor", "claude-code", "claude-desktop", "windsurf", "agent", "ide",
})

KNOWN_MCP_CLIENTS = frozenset({
    "antigravity", "cursor", "claude-code", "claude-desktop", "windsurf",
})


def mcp_client() -> str | None:
    """Client đang spawn MCP server, hoặc None nếu CLI/web."""
    explicit = (os.environ.get("SB_MCP_CLIENT") or "").strip().lower()
    if explicit:
        return explicit
    if os.environ.get("ANTIGRAVITY_MCP_MODE") == "true":
        return "antigravity"
    # Best-effort auto-detect (client có thể không set env — vẫn nên khai báo SB_MCP_CLIENT).
    if os.environ.get("CURSOR_SESSION_ID") or os.environ.get("CURSOR_TRACE_ID"):
        return "cursor"
    if os.environ.get("CLAUDE_CODE") or os.environ.get("CLAUDE_CODE_SSE_PORT"):
        return "claude-code"
    return None


def is_mcp_process() -> bool:
    return os.environ.get("SB_MCP_SERVER") == "1"


def should_delegate_to_agent() -> bool:
    """True → wiki_ingest giao việc cho agent host (dùng subscription/token IDE)."""
    if mcp_client():
        return True
    if not is_mcp_process():
        return False
    from .config import get_settings

    return get_settings().llm_model.strip().lower() in AGENT_HOSTED_LLM_MODELS


def client_label(client: str | None = None) -> str:
    c = (client or mcp_client() or "agent").lower()
    return {
        "cursor": "Cursor",
        "claude-code": "Claude Code",
        "claude-desktop": "Claude Desktop",
        "antigravity": "Antigravity",
        "windsurf": "Windsurf",
    }.get(c, c)
