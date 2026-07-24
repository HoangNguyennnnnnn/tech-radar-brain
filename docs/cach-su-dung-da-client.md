# Cách dùng Bộ Não Thứ Hai trên NHIỀU AI (Antigravity · Claude · Claude Code · Cursor · …)

> Mục tiêu Theme 02: mọi AI học **thông tin cá nhân/local của bạn** → trở thành **"○○さんAI"** →
> quyết định/trả lời nhanh & đúng chất bạn. File này là *cách DÙNG hằng ngày* (setup kết nối: xem
> [mcp-setup.md](mcp-setup.md)).

## 1. Mô hình: 1 bộ não — nhiều AI cùng đọc/ghi

```
                       ┌─────────── vault/ (kiến thức CÁ NHÂN) ───────────┐
   Antigravity ─┐      │  00_Inbox (nguồn thô)  →  _Wiki (trang biên dịch) │
   Claude Desktop┤     │  + _Persona.md ("chất bạn")                        │
   Claude Code  ─┼─MCP─┤                                                    │
   Cursor       ─┤     └────────────────────────────────────────────────────┘
   (AI khác)    ─┘  server "secondbrain" → vault ·  server "tech-radar" → radar-vault
```

- **Cùng 1 vault, mọi client thấy như nhau.** Ghi ở Claude Code → hỏi ở Cursor vẫn thấy.
- **Hai server:** `secondbrain` = kiến thức cá nhân · `tech-radar` = tin công nghệ mới. Client tự
  chọn đúng server (mô tả tool tự nhận diện) — hỏi "gần đây có gì mới" → tech-radar; hỏi kiến thức
  → secondbrain.
- **Không khoá 1 AI.** Route theo việc: Claude (suy luận/biên dịch) · Gemini/Antigravity (gom rẻ) ·
  Ollama (riêng tư/offline). Cùng đọc/ghi 1 vault.

## 2. Kết nối từng client (1 lần) — chi tiết ở [mcp-setup.md](mcp-setup.md)

| AI | Cách nối | Ghi chú |
|---|---|---|
| **Claude Code** (VSCode) | `.mcp.json` gốc dự án **có sẵn** → Reload Window → Allow | Nhanh nhất |
| **Cursor** | `.cursor/mcp.json` gốc dự án **có sẵn** → bật trong Settings → MCP | |
| **Antigravity** | Settings → MCP → Add server → dán khối JSON | `"env": {"SB_MCP_CLIENT": "antigravity"}` |
| **Cursor** | `.cursor/mcp.json` | `"env": {"SB_MCP_CLIENT": "cursor"}` |
| **Claude Code** | `.mcp.json` | `"env": {"SB_MCP_CLIENT": "claude-code"}` |
| **Claude Desktop** | `%APPDATA%\Claude\claude_desktop_config.json` → thêm khoá → mở lại hẳn | |
| **AI khác** (Windsurf, VS Code Copilot…) | Bất kỳ client hỗ trợ MCP: cùng lệnh `uv run --directory <repo> sb-mcp` | Chuẩn MCP mở |

> Kiểm nhanh: hỏi client *"liệt kê MCP tool đang có"* → phải thấy `read_brain`, `wiki_ingest`…
> (15 tool). Hoặc chạy tay: `uv run sb-mcp` rồi gửi 1 dòng JSON-RPC `initialize`.

## 3. Vòng dùng HẰNG NGÀY — đúng 3 mục tiêu Theme 02

### ① Dạy AI thông tin cá nhân/local (thứ AI public KHÔNG có)
Thả nguồn thô rồi bảo AI **biên dịch** (đừng chỉ dán vào chat — sẽ trôi mất):
- *"Đọc trang này lưu vào não: <URL>"* → client gọi `capture_from_url` → `wiki_ingest`.
- *"Đọc file báo cáo.docx này rồi tổng hợp vào wiki"* → `capture_file` → `wiki_ingest`.
- Vừa chat vừa học ra điều hay: *"Lưu kiến thức này vào não"* → `save_learning` (tự gắn `[[link]]`).

### ② Biến MỌI AI thành "○○さんAI"
`_Persona.md` (chắt lọc từ chính vault) được **tiêm tự động** vào mọi câu trả lời qua `read_brain`.
- *"Trong não tôi có gì về GraphRAG?"* → trả lời theo kiến thức + **chất bạn**, kèm `(Từ wiki: …)`.
- Cập nhật chất bạn khi vault đổi nhiều: `uv run sb wiki persona` (hoặc bảo AI chạy).

### ③ Quyết định/báo cáo nhanh
- *"Tổng hợp giúp báo cáo về X"* → `wiki_ask(mode=auto)` trả **mẫu báo cáo** đúng loại (news/
  deepdive/compare/decision) + nguồn `[[…]]` để AI điền.
- Câu ĐA-HOP (bắc cầu nhiều trang): *"So sánh A với B rồi khuyến nghị"* → AI dùng `wiki_read` đi
  theo `[[link]]` qua nhiều trang.

### ④ Nguyên tắc **余分な情報** (đừng nhồi thô!)
Đã kiểm chứng: nhồi hết thông tin thô → retrieval loạn (recall@1 chỉ 28%); **biên dịch + hợp nhất**
→ 85% và phẳng dưới nhiễu ([kiem-chung-second-brain.md](kiem-chung-second-brain.md)). Nên:
- ✅ Nói *"tổng hợp/biên dịch vào wiki"* (ingest hợp nhất, bỏ trùng) — KHÔNG dán 20 bài thô vào chat.
- ✅ Trùng lặp → để hệ tự gộp (`wiki_update` bổ sung, không tạo trùng; `radar merge` gộp chủ đề).

## 4. Câu nói mẫu (nói tự nhiên, client tự gọi tool)

| Muốn | Nói với AI |
|---|---|
| Dạy 1 nguồn | "Lưu bài này vào não giúp tôi: `<URL>`" |
| Hỏi kiến thức | "Trong bộ não có gì về `<chủ đề>`? Trả lời theo wiki." |
| Tin công nghệ mới | "Gần đây có gì mới về AI?" → (tự dùng server tech-radar) |
| Báo cáo | "Viết báo cáo so sánh `<A>` và `<B>` từ bộ não, kèm nguồn" |
| Lưu điều vừa học | "Lưu kiến thức vừa trao đổi vào vault" |
| Dọn/kiểm tra | "Chạy wiki_lint xem bộ não có lỗi gì không" |

## 5. Quy tắc vàng (để bộ não KHỎE)
1. **Tra bộ não TRƯỚC khi search web** — bảo AI "tra wiki trước".
2. **Nguồn thô bất biến** — AI chỉ ghi vào `_Wiki/`, không sửa `00_Inbox/` của bạn.
3. **Note nhạy cảm không lên cloud** — hệ tự chặn secret/khoá/số thẻ; note riêng để trong `secret/`
   hoặc dùng AI local (Ollama) qua `task=privacy`.
4. **Duyệt định kỳ** — trang `status=review` là hàng chờ bạn chốt `evergreen`.
