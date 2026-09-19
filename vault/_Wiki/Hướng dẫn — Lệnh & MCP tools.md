---
source_count: 0
sources: []
status: evergreen
tags:
- type/guide
- domain/pkm
type: guide
updated: '2026-09-18'
---

# Hướng dẫn — Lệnh & MCP tools

> Tra cứu nhanh. Workflow đầy đủ ở [[Hướng dẫn — Sử dụng hằng ngày]].

## Lệnh CLI (`sb ...`)
| Lệnh | Việc |
|---|---|
| `sb init --create` | Tạo cấu trúc PARA + `_Wiki` |
| `sb capture url\|file\|commit\|rss\|meeting <...>` | Nạp nguồn → `00_Inbox/` (thô, bất biến) |
| `sb wiki ingest <note> [--verify]` | Nguồn → phân rã nhiều trang wiki (cần [[Large Language Model|LLM]]) |
| `sb wiki query "<hỏi>"` | [[Thuật toán — Hybrid Search|Hybrid search]] xếp hạng, `index.md` bù trang sót → trang liên quan (0 LLM) |
| `sb wiki ask "<hỏi>"` | Truy hồi + LLM trả lời kèm trích nguồn (cần LLM) |
| `sb wiki search "<từ khoá>"` | [[Thuật toán — BM25|BM25]] + [[Cosine similarity|cosine]] trên `_Wiki` |
| `sb wiki dream [--write-insights N]` | Weak-tie + nguồn quên + coverage; tuỳ chọn sinh Insight draft |
| `sb wiki lint` | Sức khoẻ wiki: orphan/broken/mâu thuẫn/nguồn không truy được |
| `sb wiki index` | Sinh lại `index.md` |
| `sb wiki measure --report` | Tỷ lệ tái dùng + recall + latency |
| `sb wiki repair [--summaries] [--apply]` | Chuẩn hoá frontmatter theo `_SCHEMA` (gỡ file lạ, `source_count`, đưa dòng `Aliases:` trong thân lên `aliases`, sinh `summary` thiếu bằng LLM) — DRY-RUN mặc định |
| `sb wiki gate` | Cổng pre-commit 0 LLM: chặn YAML hỏng / link gãy / case-collision |
| `sb wiki dedupe` → `sb wiki merge "<GIỮ>" "<GỘP>" [--apply]` | Tìm trang trùng nghĩa ([[Cosine similarity|cosine]]) → gộp zero-loss + redirect link (tên cũ thành alias) |
| `sb wiki rename "<CŨ>" "<MỚI>" [--apply]` | Đổi tên trang (tên cũ sai nghĩa) + redirect mọi link |
| `sb wiki link [--apply]` | Nối wikilink tự động (từ-điển alias → cổng ngữ nghĩa) |
| `sb eval qa` | Recall@k của đường truy hồi thật (`query_context`), 0 LLM |
| `sb eval ragas [--n N]` | [[RAGAS (Retrieval Augmented Generation Assessment)|RAGAS]]: chấm CÂU TRẢ LỜI (faithfulness, answer relevancy + trần đo được, context precision/recall) — cần LLM, chạy trên bản sao vault |
| `sb link <note>` | Gợi ý note liên quan ([[Cosine similarity|cosine]], 0 LLM) |

> Cài LLM cục bộ để chạy ingest/ask không cần agent: đặt `SB_LLM_MODEL` (Ollama/API) trong `.env`.
> `--extra pdf` để đọc PDF; `--extra ai` để có LLM + embedding.

## MCP tools (cho AI agent: Antigravity / Claude / Cursor…)
Xem cách nối: [[Tong-quan-ve-MCP-Second-Brain]].

| Tool | Việc |
|---|---|
| `read_brain` | Tra não (wiki trước, fallback note thô) + tiêm persona |
| `wiki_query` | [[Thuật toán — Hybrid Search|Hybrid search]] (index bù) → trang liên quan |
| `wiki_ask` | Trả `report_template` (mẫu đúng loại câu hỏi) + `pages` để agent điền báo cáo |
| `wiki_read` | Đọc nguyên trang + các wikilink RA → đi theo link cho câu đa-hop |
| `wiki_ingest` | Tổng hợp 1 nguồn → nhiều trang (dưới [[Antigravity]]: giao việc cho agent) |
| `wiki_save` | Lưu/ghi đè 1 trang; trả `decision` (add/update/noop) + `auto_linked` |
| `wiki_update` | **Bổ sung** vào trang đã có (không ghi đè); `contradicts=` để gắn cờ ⚠️ |
| `wiki_supersede` | Thông tin mới **đè** cái cũ; claim cũ vào `## Đã thay thế (lịch sử)` |
| `wiki_dream` | Weak-tie + nguồn quên + coverage → gợi ý tự sinh Insight |
| `wiki_lint` | Health-check wiki |
| `save_learning` | Lưu câu trả lời giá trị thành trang (tự gắn wikilink) |
| `capture_from_url` / `capture_file` | Nạp web / file Office-PDF → `00_Inbox/` |
| `list_notes` / `reflect_to_brain` | Liệt kê note / ghi nhanh ghi chú |

## Khi nào dùng tool nào? (cập nhật bộ nhớ)
- Khái niệm **mới hoàn toàn** → `wiki_save` (tạo trang).
- Khái niệm **đã có**, thêm ý → `wiki_update`.
- Thông tin mới **trái** cái cũ → `wiki_update(contradicts="claim cũ")` → ⚠️ chờ duyệt.
- Cái cũ **SAI/lỗi thời** → `wiki_supersede(old, new)` → cũ vào lịch sử.
- Sau khi đổi 1 trang → đọc `review_neighbors` để rà các trang liên quan.

## Đã thay thế (lịch sử)
- [2026-09-18] ~~`wiki_query`: Index-first search → trang liên quan~~ → Hybrid search (index bù) → trang liên quan
- [2026-09-18] ~~`sb wiki query`: Index-first hybrid search → trang liên quan (0 LLM)~~ → Hybrid search xếp hạng, `index.md` bù trang sót (index-first từng đẩy trang đúng khỏi top-k)