---
source_count: 0
sources: []
status: evergreen
tags:
- type/guide
- domain/dev
type: guide
updated: 2026-07-24
---

# Kiến trúc — Hai chế độ chạy

> Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. Điểm dễ nhầm nhất của project.

## Bảng so sánh
| | **[[Antigravity]] / Claude (agent)** | **CLI / lập trình** |
|---|---|---|
| `SB_LLM_MODEL` | `antigravity` (IDE giữ [[Large Language Model|LLM]]) | model litellm thật (Ollama/API) |
| Ai tổng hợp? | **Chính AI-agent** | hàm `llm.complete()` |
| Vào não qua | **MCP** (15 tools) | lệnh `sb ...` |
| `wiki_ingest` làm gì | Trả **delegate dict** giao việc | Chạy full synthesis trong `wiki.ingest()` |

## Vì sao có "delegate"?
`"antigravity"` **không phải** model litellm thật → `wiki_ingest` (vốn gọi `llm.complete`) không tự
tổng hợp được. Nên dưới Antigravity, `mcp_server.wiki_ingest()` **giao việc lại** cho agent: trả về
```json
{ "action": "delegate_to_agent",
  "message": "protocol 4 bước (PHÂN RÃ / ĐỐI CHIẾU / MÂU THUẪN-ĐÈ / LƯU+LAN TOẢ)",
  "source_content": "...", "source_outline": [...],
  "existing_pages": [{title, type, summary}], "suggested_min_pages": N }
```
- `existing_pages` = `wiki.page_digest()` (kèm summary) → agent **đối chiếu** để ground link, không đoán mò.
- `source_outline` = heading nguồn → khung gợi ý phân rã nhiều trang.
- Agent tự viết rồi gọi `wiki_save` / `wiki_update` / `wiki_supersede`.

## MCP server (`mcp_server.py`)
- JSON-RPC qua **stdio**, UTF-8. Request không có `id` (notification) → trả `None` (không phải lỗi).
- 15 tools: xem [[Hướng dẫn — Lệnh & MCP tools]] và [[Tham chiếu — Cấu hình & cài đặt]].
- Mỗi tool đọc/ghi qua `wiki.*` rồi trả dict (kèm feedback: `decision`, `auto_linked`,
  `broken_links`, `review_neighbors`…).

→ Kết nối MCP cho từng client: [[Tong-quan-ve-MCP-Second-Brain]].