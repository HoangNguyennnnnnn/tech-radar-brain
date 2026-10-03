---
type: guide
source_count: 0
sources: []
status: evergreen
tags:
- type/guide
- domain/pkm
updated: '2026-10-03'
---

# Hướng dẫn — Second Brain vận hành thế nào

> [!abstract] Tóm tắt 1 câu
> "Bộ não thứ hai" **biên dịch kiến thức MỘT LẦN** vào wiki markdown liên kết chéo (pattern
> [[Large Language Model|LLM]]-Wiki của Karpathy), rồi giữ luôn cập nhật — thay vì RAG tra-cứu-lại mỗi lần hỏi.

## Triết lý: khác RAG ở đâu?
- **RAG**: mỗi câu hỏi → lục lại [[Raw sources|tài liệu thô]] từ đầu → tốn token, dễ ảo giác.
- **[[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]] (ta)**: LLM đọc nguồn **một lần**, viết thành trang concept gọn, liên kết chéo bằng
  wikilink, rồi tái dùng mãi. Kiến thức **tích luỹ** (compounding) chứ không tính lại.

## Ba lớp dữ liệu
| Lớp | Ở đâu | Ai sửa |
|---|---|---|
| **Nguồn thô** (bất biến) | `00_Inbox/` — thả MỌI nguồn vào | Bạn curate; **AI chỉ đọc** |
| **Wiki** (tích luỹ) | `_Wiki/` — trang concept + `index.md` + `log.md` | **AI sở hữu hoàn toàn** |
| **Schema** | `_Wiki/_meta/_SCHEMA.md` | Bạn + AI cùng tiến hoá |

## Ba thao tác cốt lõi
1. **Capture** → nạp nguồn thô vào `00_Inbox/` (web, file Office/PDF, commit, RSS, meeting).
2. **[[Tool — Ingest & WiCER|Ingest]]** → AI **phân rã 1 nguồn → NHIỀU trang** concept/entity liên kết chéo, ground link
   vào trang đã có.
3. **Query / Ask** → đọc `index.md` trước → drill trang liên quan → trả lời **kèm trích nguồn**.

## Memory Evolution v4.0 (điểm mạnh mới — theo [[A-MEM (Agentic Memory)]] + [[Mem0]])
Bộ não **không chỉ thêm trang**, mà **tiến hoá** như trí nhớ thật:
- **ADD / UPDATE / NOOP**: khái niệm đã có trang → *cập nhật* thay vì tạo trùng ([[Mem0]]).
- **Merge an toàn**: thông tin mới **bổ sung** vào trang cũ, KHÔNG ghi đè → không mất fact.
- **Supersede**: claim cũ SAI → đưa vào `## Đã thay thế (lịch sử)` (gạch ngang), không xoá.
- **Xung đột thông tin**: khi trái nhau → AI gắn callout cảnh báo (`[!warning]`) để **bạn duyệt**,
  AI không tự quyết bên nào đúng.
- **Tự nối (evolve)**: viết xong 1 trang → tự thêm link 2 chiều tới trang giống nhau.
- **Lan toả (propagation)**: đổi trang X → liệt kê trang trỏ tới X để rà lại.

## Tự bảo trì
- **[[Nightly Dreaming (LLM Wiki)]]** (`wiki dream`): tìm **liên kết yếu** (giống nhau nhưng chưa
  nối) + nguồn bị bỏ quên + trang thiếu nguồn — 0 token.
- **Lint** (`wiki lint`): orphan / broken link / mâu thuẫn / nguồn không truy được / coverage.

## Vào não bằng cách nào?
- **[[AI Agent]]** ([[Antigravity]], Claude…) qua **MCP** — xem [[Tong-quan-ve-MCP-Second-Brain]].
- **Dòng lệnh** `sb ...` — xem [[Hướng dẫn — Lệnh & MCP tools]].

→ Bắt đầu dùng: [[Hướng dẫn — Sử dụng hằng ngày]].