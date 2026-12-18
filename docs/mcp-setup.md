# Setup MCP "Second Brain" cho các AI agent

> Mục tiêu: để Claude Code / Antigravity / Cursor / Claude Desktop… gọi thẳng "bộ não"
> (`read_brain`, `wiki_ingest`, `wiki_query`…) bằng cách nói chuyện tự nhiên.
> Tất cả client dùng **cùng một lệnh khởi chạy** `sb-mcp`, chỉ khác **chỗ đặt file config**.

---

## 0. Chuẩn bị (1 lần)

```bash
cd c:/Users/admin/Desktop/Hoc/Intern/Second_Brain
uv sync --extra ai                          # cài litellm (ingest) + fastembed (search)
                                            # model embedding tự tải ở lần dùng đầu
echo '{"jsonrpc":"2.0","method":"initialize","params":{},"id":1}' | uv run sb-mcp
# ↑ phải in ra 1 dòng JSON serverInfo "secondbrain" → server chạy được
```

> Token LLM (cho `ingest`/`ask`) điền trong `.env` — xem README. Search/lint/query **không cần** LLM.

---

## 1. Khối config dùng chung

Mọi client đều dùng đoạn này (Windows — dùng **đường dẫn `uv.exe` đầy đủ** để tránh lỗi
"The system cannot find the path specified"):

```json
{
  "mcpServers": {
    "secondbrain": {
      "command": "C:\\Users\\admin\\AppData\\Local\\Programs\\Python\\Python310\\Scripts\\uv.exe",
      "args": ["run", "--directory", "c:/Users/admin/Desktop/Hoc/Intern/Second_Brain", "sb-mcp"],
      "env": { "SB_MCP_CLIENT": "cursor" }
    }
  }
}
```

Giá trị `SB_MCP_CLIENT`: `cursor` · `claude-code` · `claude-desktop` · `antigravity` · `windsurf`.

> Khi có `SB_MCP_CLIENT`, `wiki_ingest` **không** đốt `GEMINI_API_KEY` trong `.env` — agent host
> (Cursor/Claude/Antigravity) tự tổng hợp bằng subscription của bạn rồi gọi `wiki_save`.
> CLI `sb wiki ingest` vẫn dùng `SB_LLM_COMPILE` / API key trong `.env`.

> Tìm đường dẫn `uv.exe` máy bạn: PowerShell → `(Get-Command uv).Source`.

---

## 2. Đặt config ở đâu — theo từng agent

| Agent | File config | Phạm vi |
|---|---|---|
| **Claude Code (VSCode ext)** | `.mcp.json` ở gốc dự án — **đã tạo sẵn** ✅ | Dự án này |
| **Claude Code (CLI)** | `claude mcp add` (xem dưới) hoặc cùng `.mcp.json` | User / dự án |
| **Claude Desktop** | `%APPDATA%\Claude\claude_desktop_config.json` | Toàn máy |
| **Antigravity** | Settings → **MCP / Tools** → Add server (hoặc file `mcp_config.json` của Antigravity) | Toàn máy |
| **Cursor** | `.cursor/mcp.json` ở gốc dự án — **đã tạo sẵn** ✅ | Dự án này |
| **Windsurf** | `~/.codeium/windsurf/mcp_config.json` | Toàn máy |

Với các file `*_config.json` **đã có sẵn server khác**: chỉ **thêm** khoá `"secondbrain"` vào
trong `"mcpServers"`, đừng ghi đè cả file.

### Claude Code (VSCode extension) — nhanh nhất
1. `.mcp.json` đã có ở gốc dự án.
2. `Ctrl+Shift+P` → **Developer: Reload Window**.
3. Claude Code hỏi duyệt server `secondbrain` → **Allow**.
4. Thử: *"tra trong não xem có gì về GraphRAG"*.

### Claude Code (CLI) — global mọi thư mục
CLI npm trên máy này đang hỏng (thiếu binary). Cài lại rồi đăng ký user-scope:
```bash
npm install -g @anthropic-ai/claude-code
claude mcp add -s user secondbrain -- "C:\Users\admin\AppData\Local\Programs\Python\Python310\Scripts\uv.exe" run --directory c:/Users/admin/Desktop/Hoc/Intern/Second_Brain sb-mcp
claude mcp list      # kiểm tra
```

### Antigravity
1. Mở **Settings → MCP** (hoặc Tools/Plugins → MCP servers).
2. "Add custom server" → dán khối JSON ở mục 1, hoặc trỏ vào file config của Antigravity.
3. Bật server `secondbrain` → reload.
   *(Thêm `"env": {"SB_MCP_CLIENT": "antigravity"}` — LLM do IDE quản lý, không cần token riêng cho ingest.)*

### Claude Desktop
1. Mở `%APPDATA%\Claude\claude_desktop_config.json` (tạo mới nếu chưa có).
2. Thêm khoá `"secondbrain"` vào `"mcpServers"` (khối ở mục 1).
3. Thoát hẳn Claude Desktop và mở lại (không chỉ đóng cửa sổ).

---

## 3. Kiểm tra đã chạy

- Trong agent, hỏi: *"liệt kê các MCP tool đang có"* → phải thấy `read_brain`, `wiki_ingest`…
- Hoặc thử thẳng: *"dùng read_brain tra giúp 'Semantic Search'"*.

**15 tool:** `read_brain` · `reflect_to_brain` · `save_learning` · `list_notes` ·
`wiki_ingest` · `wiki_query` · `wiki_ask` · `wiki_read` · `wiki_save` · `wiki_update` ·
`wiki_supersede` · `wiki_lint` · `wiki_dream` · `wiki_deep` · `conjecture_brief` · `conjecture_save` · `conjecture_plan` · `radar_focus` · `radar_focus_feedback` · `capture_from_url` · `capture_file`.

---

## 4. Sự cố thường gặp

| Triệu chứng | Cách xử lý |
|---|---|
| `The system cannot find the path specified` | Dùng **đường dẫn `uv.exe` đầy đủ** trong `command` (đã làm ở khối mục 1) |
| `claude` báo lỗi / không chạy | CLI npm hỏng → `npm install -g @anthropic-ai/claude-code` |
| Server bật nhưng tra không ra | Vault đang ít trang → `sb wiki ingest` nạp nguồn trước; hoặc kiểm tra `SB_VAULT_PATH` trong `.env` |
| Tool gọi được nhưng `ingest`/`ask` lỗi | Thiếu token LLM trong `.env` (search/lint thì không cần) |
| Đổi máy / đổi đường dẫn | Sửa lại `--directory` và `command` cho khớp máy mới (các file config này đã gitignore vì chứa path máy-cá-nhân) |
