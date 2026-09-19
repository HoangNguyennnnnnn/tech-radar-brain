"""Wizard cài đặt 1 lệnh (`sb setup`) — giết rào cản non-tech.

Hỏi vài câu (chọn AI, dán key) rồi TỰ: ghi .env, tải model embedding, tự cấu hình MCP cho
client phát hiện được (MERGE, không đè server khác), cài Obsidian/Claude Desktop, tạo shortcut
desktop mở vault trong Obsidian. Hàm THUẦN (env/mcp/shortcut) tách riêng để test.
"""

from __future__ import annotations

import json
import os
import shutil
from pathlib import Path


def _repo() -> Path:
    return Path(__file__).resolve().parent.parent.parent


# ── .env (merge, không clobber key có sẵn) ────────────────────────────────────

def env_updates(provider: str, api_key: str = "") -> dict[str, str]:
    """Khoá .env theo lựa chọn AI. gemini→key+model; ollama→model local; skip→rỗng (chỉ search)."""
    if provider == "gemini":
        return {"GEMINI_API_KEY": api_key, "SB_LLM_MODEL": "gemini/gemini-3.5-flash"}
    if provider == "ollama":
        return {"SB_LLM_MODEL": "ollama/qwen3"}
    return {}


def merge_env(existing: str, updates: dict[str, str]) -> str:
    """Cập nhật/thêm khoá, GIỮ nội dung .env cũ (không xoá key khác của user)."""
    lines = [ln for ln in (existing or "").splitlines()]
    seen = set()
    out: list[str] = []
    for ln in lines:
        k = ln.split("=", 1)[0].strip() if "=" in ln else None
        if k in updates:
            out.append(f"{k}={updates[k]}")
            seen.add(k)
        else:
            out.append(ln)
    for k, v in updates.items():
        if k not in seen:
            out.append(f"{k}={v}")
    return "\n".join(out).strip() + ("\n" if out else "")


def write_env(path: str | Path, provider: str, api_key: str = "") -> None:
    p = Path(path)
    existing = p.read_text(encoding="utf-8") if p.exists() else ""
    p.write_text(merge_env(existing, env_updates(provider, api_key)), encoding="utf-8")


# ── MCP config (merge, không đè server khác) ──────────────────────────────────

def find_uv() -> str:
    """Đường dẫn uv.exe (MCP config cần path đầy đủ trên Windows). '' nếu không thấy."""
    return shutil.which("uv") or ""


def install_git_hooks(repo: str | Path) -> bool:
    """Bật pre-commit gate (chặn commit có link gãy/case-collision) qua ``core.hooksPath``.

    Hook version-controlled ở ``.githooks/`` nhưng ``core.hooksPath`` là cấu hình LOCAL/clone
    → phải set 1 lần mỗi máy (wizard làm giúp non-tech). Fail-safe: không phải git repo / thiếu
    git / thiếu file hook → trả False, KHÔNG raise (cài đặt vẫn tiếp tục).
    """
    import subprocess

    repo = Path(repo)
    if not (repo / ".githooks" / "pre-commit").exists():
        return False
    try:
        r = subprocess.run(
            ["git", "config", "core.hooksPath", ".githooks"],
            cwd=str(repo), capture_output=True, text=True, timeout=15,
        )
        return r.returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def mcp_snippet(uv_path: str, repo: str | Path, *, client: str = "") -> dict:
    """Khối MCP server; ``client`` = cursor | claude-code | claude-desktop | antigravity."""
    out: dict = {"command": uv_path, "args": ["run", "--directory", str(repo), "sb-mcp"]}
    if client:
        out["env"] = {"SB_MCP_CLIENT": client}
    return out


def merge_mcp_config(existing: dict | None, snippet: dict) -> dict:
    """Thêm khoá 'secondbrain' vào mcpServers, GIỮ nguyên mọi server có sẵn."""
    cfg = dict(existing or {})
    servers = dict(cfg.get("mcpServers") or {})
    servers["secondbrain"] = snippet
    cfg["mcpServers"] = servers
    return cfg


def client_config_paths(home: str | Path | None = None) -> list[tuple[str, Path, str]]:
    """(tên client, file config, SB_MCP_CLIENT) cho các AI client phổ biến."""
    home = Path(home) if home else Path.home()
    appdata = Path(os.environ.get("APPDATA") or (home / "AppData" / "Roaming"))
    repo = _repo()
    return [
        ("Claude Desktop", appdata / "Claude" / "claude_desktop_config.json", "claude-desktop"),
        ("Cursor (dự án)", repo / ".cursor" / "mcp.json", "cursor"),
        ("Claude Code (dự án)", repo / ".mcp.json", "claude-code"),
    ]


def write_mcp_config(path: str | Path, snippet: dict) -> None:
    """Đọc-merge-ghi (backup file cũ .bak). Tạo mới nếu chưa có."""
    p = Path(path)
    existing = {}
    if p.exists():
        try:
            existing = json.loads(p.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            existing = {}
        p.with_suffix(p.suffix + ".bak").write_text(
            json.dumps(existing, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(
        json.dumps(merge_mcp_config(existing, snippet), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


# ── App dùng hằng ngày: Obsidian (xem) + Claude Desktop (chat) ────────────────

_APPS: dict[str, tuple[str, list[str]]] = {
    # app → (winget id, đường dẫn exe khả dĩ TƯƠNG ĐỐI so với %LOCALAPPDATA%)
    "obsidian": ("Obsidian.Obsidian",
                 ["Obsidian/Obsidian.exe", "Programs/obsidian/Obsidian.exe"]),
    "claude": ("Anthropic.Claude",
               ["AnthropicClaude/claude.exe", "Programs/Claude/Claude.exe"]),
}


def app_installed(app: str, local_appdata: str | Path | None = None) -> bool:
    """App đã cài chưa (dò exe dưới %LOCALAPPDATA% — Electron per-user install)."""
    base = Path(local_appdata or os.environ.get("LOCALAPPDATA", ""))
    return any((base / rel).exists() for rel in _APPS[app][1])


def obsidian_uri(vault: str | Path) -> str:
    """URI obsidian://open — mở + ĐĂNG KÝ vault vào Obsidian (lần đầu)."""
    from urllib.parse import quote

    return "obsidian://open?path=" + quote(str(Path(vault).resolve()), safe="")


def winget_install(app: str) -> bool:
    """Cài app qua winget (best-effort, không văng exception)."""
    import subprocess

    try:
        r = subprocess.run(
            ["winget", "install", "-e", "--id", _APPS[app][0],
             "--accept-package-agreements", "--accept-source-agreements"],
            timeout=600,
        )
        return r.returncode == 0
    except Exception:  # noqa: BLE001
        return False


# ── Desktop shortcut (Windows) ────────────────────────────────────────────────

def shortcut_ps(desktop: str | Path, repo: str | Path) -> str:
    """Sinh lệnh PowerShell tạo shortcut '🧠 Bộ Não' → MỞ VAULT TRONG OBSIDIAN (mặt tiền
    duy nhất; bản web Control Panel đã gỡ 2026-07-19 theo quyết định chủ nhân).

    COM WScript.Shell KHÔNG lưu được tên file ngoài ANSI (emoji/'ộ' → '?' → Save() fail)
    → tạo tên tạm ASCII rồi Rename-Item sang tên Unicode (rename filesystem thì OK).
    """
    tmp = str(Path(desktop) / "_bonao_tmp.lnk")
    final_dir = str(Path(desktop))
    uri = obsidian_uri(Path(repo) / "vault")
    return (
        f"$s=(New-Object -ComObject WScript.Shell).CreateShortcut('{tmp}');"
        f"$s.TargetPath='C:\\Windows\\explorer.exe';$s.Arguments='{uri}';"
        f"$s.IconLocation='shell32.dll,13';$s.Save();"
        f"Remove-Item -LiteralPath '{final_dir}\\🧠 Bộ Não.lnk' -ErrorAction SilentlyContinue;"
        f"Rename-Item -LiteralPath '{tmp}' -NewName '🧠 Bộ Não.lnk'"
    )


def create_shortcut(desktop: str | Path, repo: str | Path) -> bool:
    """Chạy PS qua FILE .ps1 UTF-8 BOM — KHÔNG qua -Command: PowerShell 5.1 nghiền emoji/
    tiếng Việt trong tham số dòng lệnh thành '?' → tên file chứa ký tự cấm → Save() fail."""
    import subprocess
    import tempfile

    ps_file = None
    try:
        with tempfile.NamedTemporaryFile(
            "w", suffix=".ps1", delete=False, encoding="utf-8-sig",
        ) as f:
            f.write(shortcut_ps(desktop, repo) + "\n")
            ps_file = f.name
        r = subprocess.run(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps_file],
            capture_output=True, text=True, timeout=30,
        )
        return r.returncode == 0
    except Exception:  # noqa: BLE001
        return False
    finally:
        if ps_file:
            Path(ps_file).unlink(missing_ok=True)


# ── Wizard điều phối ──────────────────────────────────────────────────────────

def run_wizard() -> None:
    import typer
    from rich.console import Console

    c = Console()
    repo = _repo()
    c.print("\n[bold]🧠 Cài đặt Bộ Não Thứ Hai[/] — trả lời vài câu, mình lo phần còn lại.\n")

    # 1. Chọn AI
    c.print("[bold]1/5 · Chọn AI trả lời câu hỏi:[/]")
    c.print("  [1] Gemini (miễn phí, khuyên dùng)   [2] Ollama (chạy máy, offline)   "
            "[3] Bỏ qua (chỉ tìm kiếm)")
    choice = typer.prompt("Chọn 1/2/3", default="1").strip()
    provider = {"1": "gemini", "2": "ollama", "3": "skip"}.get(choice, "gemini")
    api_key = ""
    if provider == "gemini":
        if typer.confirm("Mở trang lấy API key miễn phí trong trình duyệt?", default=True):
            import webbrowser

            webbrowser.open("https://aistudio.google.com/app/apikey")
        api_key = typer.prompt("Dán API key (Enter để bỏ qua)", default="", show_default=False)
    write_env(repo / ".env", provider, api_key)
    c.print(f"[green]✓ Đã ghi cấu hình AI ({provider}).[/]\n")

    # 2. Model embedding (tìm kiếm ngữ nghĩa)
    c.print("[bold]2/5 · Tải model tìm kiếm (1 lần, ~1.1GB — đa ngữ Việt/Anh/Nhật):[/]")
    if typer.confirm("Tải ngay?", default=True):
        import subprocess

        subprocess.run(
            ["uv", "run", "python", "scripts/fetch_embed_model.py"], cwd=str(repo), check=False
        )
        c.print("[green]✓ Xong model.[/]\n")

    # 3. Tự cấu hình MCP (để nói chuyện với AI client)
    c.print("[bold]3/5 · Kết nối với app AI (Claude/Cursor…):[/]")
    uv_path = find_uv()
    if uv_path:
        for name, path, client in client_config_paths():
            if typer.confirm(f"Cấu hình cho {name}?", default=path.exists()):
                write_mcp_config(path, mcp_snippet(uv_path, repo, client=client))
                c.print(f"  [green]✓ {name}[/]")
    else:
        c.print("  [yellow]Không tìm thấy uv — bỏ qua MCP.[/]")
    c.print("")

    # 4. App dùng hằng ngày: Obsidian (bản đồ kiến thức) + Claude Desktop (chat với bộ não)
    c.print("[bold]4/5 · Cài app dùng hằng ngày (khuyên dùng):[/]")
    for app, label in (
        ("obsidian", "Obsidian — xem bản đồ kiến thức"),
        ("claude", "Claude Desktop — chat với bộ não"),
    ):
        if app_installed(app):
            c.print(f"  [green]✓ {label}: đã có sẵn.[/]")
        elif typer.confirm(f"Cài {label}?", default=True):
            ok = winget_install(app)
            c.print(f"  [green]✓ Đã cài {label}.[/]" if ok
                    else "  [yellow]Cài không xong (thiếu winget?) — cài tay sau cũng được.[/]")
    if app_installed("obsidian") and typer.confirm("Mở bộ não trong Obsidian ngay?", default=True):
        try:
            # AttributeError: os.startfile chỉ có trên Windows — nơi khác rơi về hướng dẫn tay
            os.startfile(obsidian_uri(repo / "vault"))  # noqa: S606 — mở app local theo URI
        except (OSError, AttributeError):
            c.print("  [yellow]Chưa mở được — mở Obsidian rồi chọn thư mục vault/ là xong.[/]")
    c.print("")

    # 5. Shortcut desktop → mở vault trong Obsidian (mặt tiền duy nhất)
    c.print("[bold]5/5 · Tạo shortcut trên desktop (mở Obsidian):[/]")
    desktop = Path.home() / "Desktop"
    if desktop.is_dir() and typer.confirm("Tạo shortcut '🧠 Bộ Não'?", default=True):
        ok = create_shortcut(desktop, repo)
        c.print("[green]✓ Đã tạo shortcut.[/]" if ok else "[yellow]Không tạo được shortcut.[/]")

    # Bật pre-commit gate (0 LLM): chặn commit có [[link]] gãy / case-collision trong _Wiki.
    if install_git_hooks(repo):
        c.print("[green]✓ Đã bật kiểm tra link gãy trước khi commit (git hook).[/]")

    c.print("\n[bold green]✅ Xong![/] Hằng ngày: [bold]chat với Claude Desktop[/] "
            "(nói 'trong bộ não có gì về X?') · bấm [bold]🧠 Bộ Não[/] để mở "
            "bản đồ kiến thức trong [bold]Obsidian[/].\n"
            "[dim]Claude Desktop cần khởi động lại 1 lần để nhận kết nối bộ não.[/]\n"
            "Lưu bài web 1 phím: cài [bold]Obsidian Web Clipper[/] + import template "
            "[bold]docs/web-clipper/second-brain.json[/] — hướng dẫn: docs/web-clipper.md\n")
