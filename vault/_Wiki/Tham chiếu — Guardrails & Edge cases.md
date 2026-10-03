---
type: guide
source_count: 0
sources: []
status: evergreen
tags:
- type/guide
- domain/dev
updated: '2026-10-03'
---

# Tham chiếu — Guardrails & Edge cases

> Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. Những gì giữ hệ thống an toàn & không sập.

## Guardrails (bất di bất dịch)
- ⛔ AI **chỉ ghi vào `_Wiki/`**. KHÔNG sửa/xoá `00_Inbox` ([[Raw sources|nguồn thô]] = dữ liệu thật) khi chưa hỏi.
- ⛔ KHÔNG commit `.env` / API key.
- ⚠️ Note nhạy cảm không gửi lên cloud [[Large Language Model|LLM]] — nghi ngờ thì hỏi.
- 🔒 `reflect_to_brain` chặn path [[Thuật toán — Multi-hop & Bandit|traversal]] (chỉ ghi trong vault).
- ✅ Trước khi báo "done": `pytest && ruff check`.

## Edge cases đã xử lý
| Tình huống | Cách xử lý |
|---|---|
| **Windows cp1252** crash khi in tiếng Việt | MCP/CLI ép UTF-8; script đặt `PYTHONIOENCODING=utf-8` |
| **Tên file Windows** bất hợp lệ | `safe_title()` thay `<>:"/\|?*` → `-`, chặn tên reserved (CON, PRN, NUL…) |
| **[[Thuật toán — Embeddings (EmbeddingGemma)|Embedding model]] thiếu/offline** | Mọi nơi dùng embed bọc `try/except` → degrade [[Thuật toán — BM25|BM25]]-only / `[]`, không sập |
| **MCP notification** (không có `id`) | Trả `None` (không phải lỗi) — trước đây sập làm "tools/list: EOF" |
| **Frontmatter LLM tự thêm** | `_strip_leading_frontmatter()` gỡ `---...---` thừa |
| **Ingest lại nguồn không đổi** | Ledger hash → `skipped` (tiết kiệm token) |
| **Ghi trùng khái niệm** | `resolve_action` → NOOP / UPDATE thay vì tạo bản trùng |
| **Ghi đè mất fact** | `merge_page` append (không đè); `supersede_claim` giữ lịch sử |
| **LLM trả sai format trang** | `_parse_pages` fallback về 1 trang |
| **Nguồn rỗng / chỉ ảnh** | office trả "(không trích được text…)" thay vì rỗng câm |

## Provenance & chống ảo giác
Xem [[Tool — Lint & Hygiene]]: D1 (gắn cờ), D2 (untraceable source), D4 (coverage gate).
Trang `⚠️ Chưa kiểm chứng` / `unsourced` chỉ để tham khảo.

## Kiểm thử
`tests/` (111 xanh) — gồm `test_integration_memory.py` chạy **toàn bộ vòng đời 8 case** end-to-end.