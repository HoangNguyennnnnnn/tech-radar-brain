---
type: moc
source_count: 0
sources: []
status: evergreen
tags:
- type/moc
- domain/pkm
- domain/dev
updated: '2026-10-03'
---

# Bản đồ — Kiến trúc kỹ thuật

> **MOC kỹ thuật**: giải thích **toàn bộ tool** ở mức module/hàm. Dành cho người muốn hiểu sâu
> hoặc phát triển tiếp. Bản dành cho người dùng: [[Bản đồ — Hướng dẫn sử dụng]].

## Tầng kiến trúc
- [[Kiến trúc — Triết lý, 3 lớp & module]] — vì sao [[Large Language Model|LLM]]-Wiki, 3 lớp dữ liệu, bản đồ code.
- [[Kiến trúc — Luồng dữ liệu end-to-end]] — đi từ [[Raw sources|nguồn thô]] tới câu trả lời.
- [[Kiến trúc — Hai chế độ chạy]] — [[Antigravity]] (agent) vs CLI (litellm), vì sao có delegate.

## Từng tool (chi tiết hàm)
- [[Tool — Capture (nạp nguồn)]] — web/gist/office/pdf/rss → `00_Inbox`.
- [[Tool — Ingest & WiCER]] — biên dịch nguồn → nhiều trang wiki + chống mất fact.
- [[Tool — Truy hồi (Search, Query, Ask)]] — hybrid [[Thuật toán — BM25|BM25]]+[[Cosine similarity|cosine]] xếp hạng, index bù trang sót, coverage gate.
- [[Tool — Dream (Nightly Dreaming)]] — weak-tie, nguồn quên, insight.
- [[Tool — Lint & Hygiene]] — 9 nhóm kiểm tra + chống ảo giác (D1/D2/D4).
- [[Tool — Memory Evolution (tổng quan)]] — tiến hoá bộ nhớ + **8 case** dưới đây.

## Memory Evolution — từng case
- [[Case 1 — ADD (khái niệm mới)]]
- [[Case 2 — MERGE (nguồn khác bổ sung)]]
- [[Case 3 — Re-ingest (ghi đè trang của nguồn)]]
- [[Case 4 — NOOP (tránh trùng lặp)]]
- [[Case 5 — Mâu thuẫn (thông tin trái nhau)]]
- [[Case 6 — Supersede (claim cũ sai)]]
- [[Case 7 — Evolve (tự nối láng giềng)]]
- [[Case 8 — Propagation (lan toả sau update)]]

## Tham chiếu
- [[Tham chiếu — Cấu hình & cài đặt]] — `.env`, extras, MCP setup.
- [[Tham chiếu — Guardrails & Edge cases]] — quy tắc an toàn + xử lý ngoại lệ.

## Nền lý thuyết
- [[A-MEM (Agentic Memory)]] · [[Mem0]] — SOTA bộ nhớ agent đứng sau Memory Evolution.

## Đã thay thế (lịch sử)
- [2026-09-18] ~~hybrid [[Thuật toán — BM25|BM25]]+[[Cosine similarity|cosine]], index-first, coverage gate.~~ → hybrid [[Thuật toán — BM25|BM25]]+[[Cosine similarity|cosine]] xếp hạng, index bù trang sót, coverage gate.