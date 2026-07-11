---
source_count: 0
sources: []
status: evergreen
tags:
- type/guide
- domain/dev
type: guide
updated: 2026-06-21
---

# Tool — Ingest & WiCER

> Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. File: `wiki.py` → `ingest()`.

## Nhiệm vụ
Biên dịch **1 nguồn thô → NHIỀU trang wiki** liên kết chéo (đúng [[Large Language Model|LLM]]-Wiki: "1 nguồn chạm 10–15 trang").

## Các bước
1. **Idempotency** — `_src_hash()` (SHA1 body) so với `.ingest_ledger.json`. Không đổi → `skipped`. `--force` bỏ qua.
2. **Phân rã** — `_compile_prompt()` yêu cầu LLM tách concept chính + entity con, ground link vào
   `existing_titles`. LLM trả `=== PAGE: <tên> ===`; `_parse_pages()` tách (fallback 1 trang).
3. **Ghi (Memory Evolution)** — `_write_pages_evolving()`:
   - Trang chưa có → `write_page` (ADD).
   - Trang đã có & nguồn này ĐÃ đóng góp → ghi đè trang của chính nó (Case 3).
   - Trang đã có nhưng nguồn KHÁC → `merge_page` (Case 2, tích luỹ).
   - Sau cùng → `evolve_neighbors` mỗi trang (Case 7).
4. **Ghi sổ** — `rebuild_index()` + `log_event(... "ingest" ...)` + cập nhật ledger.

## WiCER (tuỳ chọn `--verify`) — chống mất fact
`_synthesize_verified()` lặp ≤ 2 vòng:
```
probe = _probe_question(nguồn)          # sinh câu hỏi nhắm 1 fact quan trọng
score = _judge_answerable(trang, probe) # chấm 1–5
nếu score < 3:
    lost = _diagnose_lost()             # fact nào có ở nguồn, thiếu ở trang
    pin lost → _synthesize() lại        # ép giữ fact
```
> Cơ sở: blind compile mất 53–60% fact; probe→pin→recompile phục hồi ~80%. Tốn thêm token nên opt-in.

## Trả về
`{action, page (trang chính), pages[] (mọi trang + decision/auto_linked), source, verify?}`

## Dùng
- Agent (Antigravity): `wiki_ingest` **giao việc** cho agent (xem [[Kiến trúc — Hai chế độ chạy]]).
- CLI (cần LLM): `sb wiki ingest <note> [--verify]`.

Chi tiết quyết định ghi: [[Tool — Memory Evolution (tổng quan)]].