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

# Hướng dẫn — Sử dụng hằng ngày

> [!tip] Vòng lặp 1 ngày
> **Nạp → Tổng hợp → Hỏi → (định kỳ) Trầm tư & Duyệt.** Bạn lo tìm nguồn + hỏi câu đúng;
> bộ não lo tóm tắt, liên kết, ghi sổ. Tổng quan: [[Hướng dẫn — Second Brain vận hành thế nào]].

## 1. Nạp nguồn (Capture) → `00_Inbox/`
Thả bất cứ thứ gì đáng nhớ vào kho thô. Có thể tự thả file `.md`, hoặc:
- **Trang web / gist**: `sb capture url "<link>"`
- **File Office/PDF**: `sb capture file "bao-cao.xlsx"` (.docx/.xlsx/.pptx; .pdf cần `--extra pdf`)
- **Họp / commit / RSS**: `sb capture meeting|commit|rss ...`

> [!warning] Nguồn thô là BẤT BIẾN
> AI không sửa/xoá `00_Inbox/`. Đó là dữ liệu thật của bạn.

## 2. Tổng hợp vào não (Ingest)
Biến [[Raw sources|nguồn thô]] thành tri thức liên kết.
- **Qua [[AI Agent]] ([[Antigravity]]/Claude):** *"Tổng hợp `00_Inbox/<file>` vào não."* → agent phân rã
  thành nhiều trang, đối chiếu trang đã có (ADD/UPDATE), gắn cờ mâu thuẫn, tự nối link.
- **Qua CLI (cần Ollama/API):** `sb wiki ingest "00_Inbox/<file>"` (thêm `--verify` để [[Tool — Ingest & WiCER|chống mất fact]]).

Khi nguồn mới **mâu thuẫn** hoặc **sửa** cái cũ:
- Bổ sung thêm ý → `wiki_update`. Trái claim cũ → `wiki_update(contradicts=...)`. Claim cũ SAI →
  `wiki_supersede`. (Chi tiết ở [[Hướng dẫn — Lệnh & MCP tools]].)

## 3. Hỏi não (Query / Ask) — TRƯỚC khi search web
- **Agent:** *"Hỏi não: \<câu hỏi\>"* → trả lời dựa trên wiki, ghi rõ *(Từ wiki: \<trang\>)*.
- **CLI:** `sb wiki query "<câu hỏi>"` (tìm trang) · `sb wiki ask "<câu hỏi>"` ([[Large Language Model|LLM]] trả lời + trích nguồn).
- Câu trả lời giá trị → lưu thành trang mới (`wiki_save`) để **không trôi vào chat**.

## 4. Định kỳ: Trầm tư & Dọn dẹp
- `sb wiki dream` — gợi ý **liên kết yếu** (nên nối), **nguồn bị quên** (nên ingest), **coverage thấp**.
- `sb wiki lint` — bắt orphan / broken link / mâu thuẫn / **nguồn không truy được**.
- **Duyệt**: trang AI tự viết để `status: draft` → bạn đọc, đúng thì nâng lên `review`/`evergreen`.

## Mẹo
- ✅ Luôn **tra wiki trước**, chỉ search web khi wiki thiếu/cũ.
- ✅ Trang `⚠️ Chưa kiểm chứng` / `unsourced` chỉ để **tham khảo**, đừng tin tuyệt đối.
- ✅ Mỗi nguồn nên chạm **nhiều trang** (đúng [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]]), đừng nhồi 1 trang khổng lồ.