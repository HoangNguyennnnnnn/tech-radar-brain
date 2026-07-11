---
source_count: 0
sources: []
status: evergreen
tags:
- type/guide
- domain/dev
- case
type: guide
updated: 2026-06-21
---

# Case 5 — Mâu thuẫn (thông tin trái nhau)

> [[Tool — Memory Evolution (tổng quan)]] · trước: [[Case 4 — NOOP (tránh trùng lặp)]] · sau: [[Case 6 — Supersede (claim cũ sai)]]

## Tình huống
Thông tin mới **trái** với claim cũ, NHƯNG chưa rõ bên nào đúng (vd nguồn A nói "ra mắt 2024",
nguồn B nói "2026"). Hệ thống **không được tự ý chọn**.

## Phát hiện
Agent/người nhận ra xung đột → truyền tham số `contradicts="<claim cũ>"` khi cập nhật.

## Xử lý — `merge_page(contradicts=...)`
Thay vì append thường, chèn **callout [[Obsidian (software)|Obsidian]]** trích CẢ hai:
```
> [!warning] Mâu thuẫn (cần người duyệt) [ngày]
> **Claim cũ:** Ra mắt 2024.
> **Claim mới:** GraphRAG thực ra ra mắt 2026.
```
- `action` trả về là `"conflict"`.
- `lint.contradictions` bắt cờ này (chỉ tính khi có marker thật `[!warning]`/`⚠️ Mâu thuẫn`) →
  hiện trong `sb wiki lint` để **bạn** quyết.

## Ví dụ thật (demo)
```
merge_page(contradicts=) action: conflict
  - có callout '[!warning] Mâu thuẫn'? True
  - lint bắt mâu thuẫn?                True
```

## Hàm & file
`wiki.merge_page` (nhánh `contradicts`) + `wiki.lint` (`wiki.py`). MCP: `wiki_update(contradicts=...)`.

## Phân biệt
- Chưa rõ đúng/sai → **Case 5** (gắn cờ, chờ duyệt).
- Đã chắc cái cũ SAI → [[Case 6 — Supersede (claim cũ sai)]] (đè + lưu lịch sử).