---
type: guide
tags:
- type/guide
- domain/dev
- case
status: evergreen
updated: '2026-10-03'
source_count: 0
sources: []
---

# Case 1 — ADD (khái niệm mới)

> [[Tool — Memory Evolution (tổng quan)]] · trước: — · sau: [[Case 2 — MERGE (nguồn khác bổ sung)]]

## Tình huống
Nguồn nhắc một khái niệm **chưa có trang** nào trong wiki.

## Phát hiện
`resolve_action(vault, title)`: title không trùng, không gần-trùng trang nào → `{"action": "add"}`.

## Xử lý
`write_page()` tạo file mới với frontmatter chuẩn (`type/tags/sources/updated/status/source_count`),
`source_count = số nguồn`. Sau đó `evolve_neighbors` thử nối ([[Case 7 — Evolve (tự nối láng giềng)]]).

## Ví dụ thật (demo)
```
resolve_action: {'action': 'add', 'target': 'GraphRAG'}
→ tạo trang "GraphRAG", source_count=1
```

## Hàm & file
`wiki.resolve_action` → `wiki.write_page` (`wiki.py`). Trong [[Tool — Ingest & WiCER|ingest]]: nhánh "chưa có trang" của
`_write_pages_evolving`.

## Phân biệt
Khác [[Case 2 — MERGE (nguồn khác bổ sung)]] (trang đã có → tích luỹ) và
[[Case 4 — NOOP (tránh trùng lặp)]] (không có gì mới).