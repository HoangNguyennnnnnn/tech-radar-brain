---
type: guide
tags: [type/guide, domain/dev, case]
status: evergreen
updated: 2026-06-21
source_count: 0
sources: []
---

# Case 6 — Supersede (claim cũ sai)

> [[Tool — Memory Evolution (tổng quan)]] · trước: [[Case 5 — Mâu thuẫn (thông tin trái nhau)]] · sau: [[Case 7 — Evolve (tự nối láng giềng)]]

## Tình huống
Claim cũ **chắc chắn SAI / lỗi thời**, cần thay bằng cái đúng — nhưng vẫn muốn **giữ vết** cái cũ
để biết tri thức từng thay đổi thế nào.

## Xử lý — `supersede_claim(vault, title, old, new)`
1. Thay `old` → `new` trong **thân chính** (nếu không tìm thấy `old` thì thêm `new` vào cuối).
2. Đẩy claim cũ vào mục `## Đã thay thế (lịch sử)` dạng gạch ngang + ngày:
   `- [ngày] ~~Giá là 5 đô.~~ → Giá là 9 đô.`
3. Cập nhật `updated` + hợp nhất `sources`. **KHÔNG xoá** → giữ provenance.
4. Trả `review_neighbors` để lan toả ([[Case 8 — Propagation (lan toả sau update)]]).

## Ví dụ thật (demo)
```
supersede action: superseded | found_old: True
  - thân chính = mới ('9 đô')?          True
  - claim cũ vào lịch sử (gạch ngang)?  True   (~~Giá là 5 đô.~~)
  - có mục '## Đã thay thế (lịch sử)'?   True
```

## Hàm & file
`wiki.supersede_claim` (`wiki.py`). MCP: `wiki_supersede`.

## Phân biệt
- Bổ sung thêm ý (cái cũ vẫn đúng) → [[Case 2 — MERGE (nguồn khác bổ sung)]].
- Chưa rõ đúng/sai → [[Case 5 — Mâu thuẫn (thông tin trái nhau)]].
- Cái cũ SAI → **Case 6** (đè, giữ lịch sử).
