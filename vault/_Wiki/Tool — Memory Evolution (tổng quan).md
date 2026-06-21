---
type: guide
tags: [type/guide, domain/dev]
status: evergreen
updated: 2026-06-21
source_count: 0
sources: []
---

# Tool — Memory Evolution (tổng quan)

> Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. Lõi v4.0, theo [[A-MEM (Agentic Memory)]] + [[Mem0]].
> File: `wiki.py`. Mỗi case có note riêng (cuối trang).

## Vì sao cần "tiến hoá" thay vì chỉ "thêm"
Bộ não thật **cập nhật** ký ức khi có thông tin mới: bổ sung, sửa cái sai, gắn cờ mâu thuẫn, nối
ý liên quan. Nếu chỉ ADD trang mới → trùng lặp, mất fact, mâu thuẫn âm thầm. Memory Evolution
giải quyết việc đó.

## Quyết định trung tâm — `resolve_action()`
```
title trùng (sau safe_title)  → "noop" nếu body mới ⊂ trang cũ; ngược lại "update"
title gần trùng (difflib≥0.9) → "update" trỏ trang đó (tránh tách đôi khái niệm)
còn lại                       → "add"
```

## 8 case (bấm vào để xem chi tiết + ví dụ thật)
| # | Case | Hàm | Note |
|---|---|---|---|
| 1 | Khái niệm mới | `write_page` | [[Case 1 — ADD (khái niệm mới)]] |
| 2 | Nguồn khác bổ sung khái niệm cũ | `merge_page` | [[Case 2 — MERGE (nguồn khác bổ sung)]] |
| 3 | Re-ingest chính nguồn đó | `write_page` (ghi đè) | [[Case 3 — Re-ingest (ghi đè trang của nguồn)]] |
| 4 | Lưu lại y hệt | `resolve_action`→noop | [[Case 4 — NOOP (tránh trùng lặp)]] |
| 5 | Thông tin trái nhau | `merge_page(contradicts=)` | [[Case 5 — Mâu thuẫn (thông tin trái nhau)]] |
| 6 | Claim cũ SAI/lỗi thời | `supersede_claim` | [[Case 6 — Supersede (claim cũ sai)]] |
| 7 | Tự nối trang giống nhau | `evolve_neighbors` | [[Case 7 — Evolve (tự nối láng giềng)]] |
| 8 | Lan toả sau khi đổi 1 trang | `pages_referencing` | [[Case 8 — Propagation (lan toả sau update)]] |

## Nguyên tắc AN TOÀN
Case 2/5/6 **không bao giờ ghi đè mù** — luôn giữ fact cũ (append / lịch sử). AI **không tự quyết**
khi mâu thuẫn (chỉ gắn cờ để bạn duyệt). Xoá thật chỉ khi bạn đồng ý.

## MCP tools liên quan
`wiki_save` (decision+auto_linked) · `wiki_update` (+contradicts, review_neighbors) · `wiki_supersede`.
