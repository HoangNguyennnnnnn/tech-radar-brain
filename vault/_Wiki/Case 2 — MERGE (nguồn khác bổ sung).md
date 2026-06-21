---
type: guide
tags: [type/guide, domain/dev, case]
status: evergreen
updated: 2026-06-21
source_count: 0
sources: []
---

# Case 2 — MERGE (nguồn khác bổ sung)

> [[Tool — Memory Evolution (tổng quan)]] · trước: [[Case 1 — ADD (khái niệm mới)]] · sau: [[Case 3 — Re-ingest (ghi đè trang của nguồn)]]

## Tình huống
Một **nguồn KHÁC** mang thông tin mới về khái niệm **đã có trang**. Phải tích luỹ, KHÔNG được mất fact cũ.

## Phát hiện
`resolve_action` → `{"action": "update"}` (title đã tồn tại). Trong ingest, kiểm thêm: `src_link`
của nguồn này **chưa** nằm trong `sources` của trang → đúng là nguồn khác → MERGE.

## Xử lý — `merge_page()` (AN TOÀN, không ghi đè)
- Giữ nguyên thân cũ, **append** mục `## Cập nhật [ngày]` chứa thông tin mới.
- Hợp nhất `sources` (union) + tăng `source_count`.
- Tích hợp "thông minh" (viết lại gọn) là việc của agent qua `wiki_save`; `merge_page` là primitive
  an toàn mặc định.

## Ví dụ thật (demo)
```
resolve_action: {'action': 'update', 'target': 'GraphRAG'}
merge_page action: merged
  - 'Ra mắt 2024' còn?        True   ← fact cũ KHÔNG mất
  - 'QA doanh nghiệp' thêm?   True   ← fact mới được thêm
  - '## Cập nhật' xuất hiện?  True
  - source_count: 2                  ← hợp nhất 2 nguồn
```

## Hàm & file
`wiki.merge_page` (`wiki.py`). MCP: `wiki_update`. Trong ingest: nhánh "nguồn khác" của `_write_pages_evolving`.

## Phân biệt
Khác [[Case 3 — Re-ingest (ghi đè trang của nguồn)]] (cùng nguồn → ghi đè) và
[[Case 6 — Supersede (claim cũ sai)]] (sửa cái sai, không phải bổ sung).
