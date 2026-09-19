---
source_count: 0
sources: []
status: evergreen
tags:
- type/guide
- domain/dev
type: guide
updated: '2026-09-18'
---

# Kiến trúc — Luồng dữ liệu end-to-end

> Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. Đi từ nguồn thô tới câu trả lời.

## Sơ đồ
```
Nguồn (web/file/commit/rss)
   │  capture_*()  →  Tool: [[Tool — Capture (nạp nguồn)]]
   ▼
00_Inbox/*.md   ── _src_hash() so với .ingest_ledger.json ──┐  (không đổi → skip)
   │  ingest()  →  Tool: [[Tool — Ingest & WiCER]]          │
   ▼                                                        │
LLM phân rã → nhiều (title, body)                           │
   │  _write_pages_evolving():                              │
   │    resolve_action() → ADD / UPDATE / NOOP              │  → [[Tool — Memory Evolution (tổng quan)]]
   │    write_page() | merge_page()                         │
   │    evolve_neighbors()  (tự nối 2 chiều)                │
   ▼                                                        │
_Wiki/*.md  ── rebuild_index() + log_event() ──────────────┘
   │  query_context() → answer()  →  Tool: [[Tool — Truy hồi (Search, Query, Ask)]]
   ▼
Câu trả lời + trích nguồn
```

## Các "cổng" quan trọng
1. **Idempotency gate** (`_src_hash` + ledger): nguồn không đổi → `{action: "skipped"}`, không tốn token. `--force` để bỏ qua.
2. **Decision gate** (`resolve_action`): mỗi trang ứng viên → ADD/UPDATE/NOOP (tránh trùng/ghi đè mù).
3. **Evolution** (`evolve_neighbors`): sau khi ghi → tự nối trang giống nhau (graph tự dày).
4. **Search + index bù** (`query_context`): [[Thuật toán — Hybrid Search|hybrid search]] xếp hạng; `index.md` chỉ bù trang search sót (xếp sau).
5. **Coverage gate** (`answer`): trang thiếu nguồn chỉ tham khảo, không làm căn cứ.

## Bảo trì nền (định kỳ, 0 LLM)
- [[Tool — Dream (Nightly Dreaming)]]: tìm liên kết yếu + nguồn bị quên.
- [[Tool — Lint & Hygiene]]: orphan/broken/mâu thuẫn/provenance.

Tiếp: [[Kiến trúc — Hai chế độ chạy]].

## Đã thay thế (lịch sử)
- [2026-09-18] ~~4. **Index-first** (`query_context`): đọc `index.md` trước khi search nội dung.~~ → 4. **Search + index bù** (`query_context`): hybrid search xếp hạng; `index.md` chỉ bù trang search sót (xếp sau).