---
aliases:
- Memory Evolution
- Tiến hoá trí nhớ
- add/update/supersede
source_count: 0
sources: []
status: evergreen
summary: 'Cập nhật trí nhớ như bộ não thật: ADD/UPDATE/NOOP + supersede (giữ lịch
  sử) + tự nối láng giềng + lan toả — theo Mem0 & A-MEM, không ghi đè mù.'
tags:
- type/guide
- domain/dev
type: guide
updated: 2026-07-23
---

# Tool — Memory Evolution (tổng quan)

> Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. Lõi v4.0, theo [[A-MEM (Agentic Memory)]] + [[Mem0]].
> File: `wiki.py`. Mỗi case có note riêng (cuối trang). Trang này giải thích **vì sao "tiến hoá" chứ không chỉ "thêm"**.

## 1. Vấn đề: chỉ ADD thì bộ não hỏng dần

Bộ não thật **cập nhật** ký ức khi có thông tin mới: bổ sung chi tiết, sửa cái sai, gắn cờ mâu thuẫn, nối ý liên
quan. Nếu một hệ chỉ biết **ADD trang mới** cho mỗi nguồn → nhanh chóng: (a) **trùng lặp** (5 trang gần giống về
cùng khái niệm), (b) **mất fact** (bản mới đè bản cũ), (c) **mâu thuẫn âm thầm** (hai trang nói trái nhau mà không
ai biết). Memory Evolution là tầng logic quyết định *"nên ADD, UPDATE, hay bỏ qua"* cho mỗi lần ghi.

## 2. Bốn hành động cơ bản (kiểu Mem0)

[[Mem0]] định nghĩa bộ nhớ LLM tiến hoá qua 4 thao tác — dự án ánh xạ như sau:

| Thao tác | Khi nào | Hàm |
|---|---|---|
| **ADD** | khái niệm CHƯA có trang | `write_page` |
| **UPDATE** | khái niệm ĐÃ có → **bổ sung**, không ghi đè | `merge_page` |
| **NOOP** | nội dung mới ⊂ trang cũ (không thêm gì) | `resolve_action` → noop |
| **DELETE/SUPERSEDE** | claim cũ SAI → đưa vào "Đã thay thế (lịch sử)", không xoá trắng | `supersede_claim` |

## 3. Quyết định trung tâm — `resolve_action()`

```
title trùng (sau safe_title)   → "noop" nếu body mới ⊂ trang cũ; ngược lại "update"
title gần trùng (difflib ≥ 0.9) → "update" trỏ trang đó (tránh tách đôi một khái niệm vì lệch chữ)
còn lại                        → "add"
```
- **`difflib ≥ 0.9`** bắt các biến thể tên ("[[GraphRAG]]" vs "[[GraphRAG|Graph RAG]]") → gộp về một trang thay vì tạo trùng.
- **NOOP khi body ⊂ trang cũ:** re-ingest một nguồn không đổi sẽ không ghi gì → *idempotent* (bổ trợ cho ledger hash).

## 4. Tự nối láng giềng + lan toả (kiểu A-MEM)

- **`evolve_neighbors` (Case 7):** sau khi ghi một trang, tìm các trang **giống nghĩa** ([[Cosine similarity|cosine]] cao) mà **chưa nối**
  → tự thêm liên kết wikilink 2 chiều. Đồ thị tự **dày lên** theo thời gian — đúng tinh thần **[[A-MEM (Agentic Memory)|A-MEM]]** ([[A-MEM (Agentic Memory)|agentic memory]] tiến
  hoá kiểu [[Zettelkasten]]: ký ức mới tự tạo liên kết tới ký ức cũ liên quan).
- **Lan toả (`pages_referencing`, Case 8):** đổi một trang → trả về **danh sách trang trỏ tới nó** (`review_neighbors`)
  để rà lại → "cập nhật một chỗ, nhắc kiểm các chỗ liên đới" (giống củng cố trí nhớ lan toả).

## 5. Nguyên tắc AN TOÀN (không phá huỷ)

Case 2/5/6 **không bao giờ ghi đè mù**: MERGE luôn **giữ fact cũ** (append), mâu thuẫn thì **gắn cờ `> ⚠️ Mâu thuẫn:`**
(AI KHÔNG tự quyết bên nào đúng — để bạn duyệt), claim sai thì đưa vào **`## Đã thay thế (lịch sử)`** chứ không xoá.
→ giữ được "vì sao từng tin điều X" — khác memory ghi đè phẳng của chatbot thường. Xoá thật chỉ khi bạn đồng ý.

## 6. Tám case (bấm để xem chi tiết + ví dụ thật)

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

## 7. Nguồn (THẬT)

- **[[Mem0]]** — hệ memory cho LLM agent với thao tác ADD/UPDATE/DELETE/NOOP (xem [[Mem0]]).
- **[[A-MEM (Agentic Memory)]]** — ký ức tự tiến hoá + tự tạo liên kết kiểu [[Zettelkasten]] (xem [[A-MEM (Agentic Memory)]]).
- Liên hệ [[Forgetting curve]] / [[Spaced repetition]]: giữ-và-củng-cố thay vì ghi đè.

## 8. MCP tools liên quan
`wiki_save` (trả `decision` + `auto_linked`) · `wiki_update` (`+contradicts`, `review_neighbors`) · `wiki_supersede`.

## Liên quan
- [[Tool — Ingest & WiCER]] · [[Tool — Error Book (tự sửa lỗi)]] · [[A-MEM (Agentic Memory)]] · [[Mem0]]