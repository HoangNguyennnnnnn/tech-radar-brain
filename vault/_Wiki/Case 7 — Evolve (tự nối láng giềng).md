---
type: guide
source_count: 0
sources: []
status: evergreen
tags:
- type/guide
- domain/dev
- case
updated: '2026-10-03'
---

# Case 7 — Evolve (tự nối láng giềng)

> [[Tool — Memory Evolution (tổng quan)]] · trước: [[Case 6 — Supersede (claim cũ sai)]] · sau: [[Case 8 — Propagation (lan toả sau update)]]

## Tình huống
Sau khi viết/cập nhật 1 trang, có thể tồn tại các trang **rất giống** mà **chưa nối** → graph rời rạc.

## Xử lý — `evolve_neighbors(vault, title, k=3, threshold=0.55)`
Đây là cơ chế "link-then-evolve" của [[A-MEM (Agentic Memory)]]:
1. Lấy vector các trang (cache `_page_vectors`), tính [[Cosine similarity|cosine]] giữa trang vừa ghi và các trang khác.
2. Bỏ qua trang đã nối và trang `moc`/`guide`.
3. Top-k trang [[Cosine similarity|cosine]] ≥ threshold → **thêm link 2 chiều** (mục `## Liên quan` ở cả hai phía).
- 0 [[Large Language Model|LLM]] (chỉ [[Cosine similarity|cosine]]). Offline/no-model → trả `[]`.

## Hiệu ứng
Graph **tự dày lên** mỗi lần [[Tool — Ingest & WiCER|ingest]] mà không cần con người — backlinks + đồ thị [[Obsidian (software)|Obsidian]] phong phú dần.

## Ví dụ thật (demo, dùng embedding thật)
```
viết trang "Đồ thị tri thức" (nói về node/edge trong GraphRAG retrieval)
evolve_neighbors tự nối: ['GraphRAG']
→ "Đồ thị tri thức" và "GraphRAG" giờ link 2 chiều
```

## Hàm & file
`wiki.evolve_neighbors` + `wiki._append_related_link` (`wiki.py`). Tự động chạy trong
`_write_pages_evolving` (ingest) và sau `wiki_save`/`wiki_update`.

## Lưu ý
Ngưỡng 0.55 là "đủ giống để gợi ý"; nối hơi rộng còn hơn bỏ sót — link nằm ở `## Liên quan`, không
phá thân trang. Muốn rà các liên kết yếu mà CHƯA tự nối → dùng [[Tool — Dream (Nightly Dreaming)]].