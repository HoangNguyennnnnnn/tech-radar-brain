---
aliases:
- Prune Generic Links
- Dọn link alias phổ thông
source_count: 0
status: draft
tags:
- type/concept
- project/algorithms
type: concept
updated: '2026-07-23'
summary: "Công cụ dọn dữ liệu giúp gỡ bỏ các alias phổ thông và unlink các wikilink sai trong hệ thống radar."
---

# Thuật toán — Prune Generic Links

Công cụ **dọn dữ liệu** (0 LLM) sửa hậu quả của alias PHỔ THÔNG trong radar: link kiểu `Radar — X | từ-chung` (dạng wikilink có nhãn) trỏ về sai trang tin lẻ. File `tools/secondbrain/radar.py` → `prune_generic_links()`. Đi cùng van **[[Thuật toán — Cascade Auto-Wikilink & df-filter|df-filter]]** ([[Thuật toán — Cascade Auto-Wikilink & df-filter]]) — [[Thuật toán — Cascade Auto-Wikilink & df-filter|df-filter]] *chặn tái diễn*, prune *dọn cái đã lỡ*.

## Cách chạy
1. Thu mọi `aliases` của trang topic radar; tính **df** (số thân trang nhắc tới) cho từng alias.
2. `generic = {alias : df ≥ min_df}` (mặc định 4).
3. Với mỗi trang:
   - **Gỡ** alias chung khỏi frontmatter.
   - **Unlink** một wikilink `Radar — X | nhãn` khi `nhãn` là từ chung → biến thành **chữ thường** (giữ nghĩa, bỏ link sai).
   - **GIỮ nguyên** link sang bản `(chi tiết)`, link Nguồn `raw-slug | …`, link Liên quan `Radar — Y` (nhãn = full title, không phải từ chung).
4. `apply` → ghi + `rebuild_index`. Mặc định **DRY-RUN** (báo số + ví dụ).

## Kiểm chứng thực tế
Trên radar-vault: gỡ **110 link sai + 346 alias chung / 186 trang** → re-audit **0 link sai còn lại**, `lint broken_links = 0` (chỉ GỠ link nên không tạo link treo).

## Cách dùng
```bash
sb radar prune-links                 # DRY-RUN: xem số link sai + alias chung
sb radar prune-links --min-df 4 --apply
```

## Liên quan
- [[Thuật toán — Graph Boost (PPR)]]
- [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]] · [[Thuật toán — Cascade Auto-Wikilink & df-filter]]