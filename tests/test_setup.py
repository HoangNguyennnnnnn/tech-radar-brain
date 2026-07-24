"""Test wizard cài đặt (setup.py) — hàm thuần: .env merge, MCP merge không đè, shortcut."""

from __future__ import annotations

import json
from pathlib import Path

from secondbrain import setup


def test_env_updates_by_provider():
    g = setup.env_updates("gemini", "KEY123")
    assert g["GEMINI_API_KEY"] == "KEY123" and "gemini/" in g["SB_LLM_MODEL"]
    assert "ollama/" in setup.env_updates("ollama")["SB_LLM_MODEL"]
    assert setup.env_updates("skip") == {}                      # chỉ search → không key


def test_merge_env_preserves_existing_keys():
    existing = "OTHER_KEY=keepme\nSB_VAULT_PATH=/x\n"
    out = setup.merge_env(existing, {"GEMINI_API_KEY": "NEW"})
    assert "OTHER_KEY=keepme" in out and "SB_VAULT_PATH=/x" in out
    assert "GEMINI_API_KEY=NEW" in out


def test_merge_env_updates_in_place():
    out = setup.merge_env("GEMINI_API_KEY=old\n", {"GEMINI_API_KEY": "new"})
    assert out.count("GEMINI_API_KEY") == 1 and "GEMINI_API_KEY=new" in out


def test_write_env_roundtrip(tmp_path: Path):
    f = tmp_path / ".env"
    f.write_text("KEEP=1\n", encoding="utf-8")
    setup.write_env(f, "gemini", "ABC")
    txt = f.read_text(encoding="utf-8")
    assert "KEEP=1" in txt and "GEMINI_API_KEY=ABC" in txt


def test_merge_mcp_config_keeps_other_servers():
    existing = {"mcpServers": {"other": {"command": "x"}}}
    out = setup.merge_mcp_config(existing, {"command": "uv", "args": ["run"]})
    assert "other" in out["mcpServers"]                          # KHÔNG xoá server khác
    assert out["mcpServers"]["secondbrain"]["command"] == "uv"


def test_write_mcp_config_backs_up_and_merges(tmp_path: Path):
    p = tmp_path / "mcp.json"
    p.write_text(json.dumps({"mcpServers": {"foo": {"command": "c"}}}), encoding="utf-8")
    setup.write_mcp_config(p, {"command": "uv", "args": ["run"]})
    cfg = json.loads(p.read_text(encoding="utf-8"))
    assert "foo" in cfg["mcpServers"] and "secondbrain" in cfg["mcpServers"]
    assert (tmp_path / "mcp.json.bak").exists()                  # có backup file cũ


def test_mcp_snippet_shape():
    s = setup.mcp_snippet("C:/uv.exe", "C:/repo")
    assert s["command"] == "C:/uv.exe" and s["args"][-1] == "sb-mcp"
    s2 = setup.mcp_snippet("C:/uv.exe", "C:/repo", client="cursor")
    assert s2["env"]["SB_MCP_CLIENT"] == "cursor"


def test_client_config_paths_lists_known(tmp_path: Path):
    paths = setup.client_config_paths(home=tmp_path)
    names = {n for n, _, _ in paths}
    assert "Claude Desktop" in names and any("mcp" in str(p).lower() for _, p, _ in paths)
    clients = {c for _, _, c in paths}
    assert "cursor" in clients and "claude-code" in clients


def test_shortcut_ps_opens_obsidian():
    """Shortcut 🧠 mở vault trong Obsidian (bản web đã gỡ); tạo tên tạm ASCII rồi rename
    Unicode (COM không lưu được tên ngoài ANSI)."""
    ps = setup.shortcut_ps("C:/Desktop", "C:/repo")
    assert "obsidian://open" in ps and "WScript.Shell" in ps
    assert "_bonao_tmp.lnk" in ps and "Rename-Item" in ps and "Bộ Não" in ps
    assert "sb app" not in ps


def test_app_installed_detects_exe(tmp_path: Path):
    """Dò exe dưới %LOCALAPPDATA% (mock) — có file → True, không → False."""
    assert setup.app_installed("obsidian", local_appdata=tmp_path) is False
    exe = tmp_path / "Obsidian" / "Obsidian.exe"
    exe.parent.mkdir(parents=True)
    exe.write_bytes(b"")
    assert setup.app_installed("obsidian", local_appdata=tmp_path) is True
    assert setup.app_installed("claude", local_appdata=tmp_path) is False


def test_obsidian_uri_encodes_path():
    uri = setup.obsidian_uri(Path("C:/Users/x y/Second Brain/vault"))
    assert uri.startswith("obsidian://open?path=")
    assert " " not in uri and "%20" in uri            # space phải được encode


def test_apps_registry_has_winget_ids():
    for app, (wid, rels) in setup._APPS.items():
        assert "." in wid and rels, app               # winget id dạng Nhà.Tên + ≥1 đường dò


def test_install_git_hooks_failsafe_without_hook_file(tmp_path: Path):
    # Fail-safe: thư mục KHÔNG có .githooks/pre-commit → trả False, KHÔNG raise (wizard chạy tiếp).
    assert setup.install_git_hooks(tmp_path) is False
