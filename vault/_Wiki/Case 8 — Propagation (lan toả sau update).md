---
type: guide
tags: [type/guide, domain/dev, case]
status: evergreen
updated: 2026-06-21
source_count: 0
sources: []
---

# Case 8 — Propagation (lan toả sau update)

> [[Tool — Memory Evolution (tổng quan)]] · trước: [[Case 7 — Evolve (tự nối láng giềng)]] · sau: —

## Tình huống
Bạn vừa **đổi trang X** (merge/supersede). Các trang **trỏ tới X** có thể đang nhắc thông tin cũ →
cần rà lại = "cập nhật bộ nhớ lan toả" (retroactive update của [[A-MEM (Agentic Memory)]]).

## Xử lý — `pages_referencing(vault, title)`
Quét mọi trang, trả về những trang có **link tới X** trong thân (inbound links của X). `wiki_update` và
`wiki_supersede` **tự đính kèm** danh sách này dưới khoá `review_neighbors` → agent rà từng trang đó.

## Ví dụ thật (demo)
```
sau khi GraphRAG đổi:
pages_referencing('GraphRAG') = ['Đồ thị tri thức', 'Ứng dụng RAG']
→ 2 trang này nên được đọc lại xem có cần cập nhật theo GraphRAG không
```

## Vì sao quan trọng
Không có propagation → sửa 1 chỗ nhưng các trang khác vẫn "nhớ" cái cũ → bộ nhớ mâu thuẫn ngầm.
Đây là điểm khiến hệ thống giống **trí nhớ sống** chứ không phải kho tĩnh.

## Hàm & file
`wiki.pages_referencing` (`wiki.py`). MCP: trả trong `wiki_update`/`wiki_supersede` (`review_neighbors`).
Bổ trợ: [[Tool — Dream (Nightly Dreaming)]] tìm liên kết yếu trên toàn vault.
