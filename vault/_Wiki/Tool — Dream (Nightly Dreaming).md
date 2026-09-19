---
source_count: 0
sources: []
status: evergreen
tags:
- type/guide
- domain/dev
type: guide
updated: '2026-06-22'
---

# Tool — Dream (Nightly Dreaming)

> Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. File: `wiki.py` → `dream`. Nền: [[Nightly Dreaming (LLM Wiki)]].

## Nhiệm vụ
"Trầm tư" định kỳ (0 [[Large Language Model|LLM]]): tìm điều cần làm mà mắt thường khó thấy.

## Ba thành phần (`DreamReport`)
| Thành phần | Hàm | Logic |
|---|---|---|
| **Weak-tie** | `weak_ties()` | Mọi cặp trang: [[Cosine similarity|cosine]] ≥ `threshold` (mặc định 0.55) **và chưa nối** → gợi ý liên kết. Loại trang `moc`/`guide`. |
| **Nguồn bị quên** | `forgotten_sources()` | Note `00_Inbox` **không có** trong `.ingest_ledger.json` → chưa từng ingest |
| **Coverage thấp** | trong `dream()` | Trang `source_count = 0` |

## Cơ chế weak-tie (chi tiết)
- Dùng lại [[Embedding Cache|vector cache]] của search (`_page_vectors`) → 0 token.
- Xây đồ thị link hiện có (`_link_graph`); cặp đã nối → bỏ qua.
- O(n²) [[Cosine similarity|cosine]] — đủ nhanh ở quy mô vừa; offline/no-model → trả `[]` (degrade).

## Sinh Insight (tuỳ chọn)
`generate_insight(vault, A, B)`: từ 1 cặp weak-tie → trang draft "Insight — A ↔ B".
- Có LLM → tổng hợp góc nhìn chung; không LLM → **stub** có cấu trúc để người/agent viết tiếp.
- Luôn `status=draft` → [[Tool — Lint & Hygiene]] bắt để duyệt.

## Tự trị nền
`.github/workflows/nightly.yml`: cron 02:00 (VN) chạy `dream` + `lint` + `index`, commit báo cáo
(kích hoạt khi repo có remote). Insight (LLM) là việc của agent.

## Dùng
- Agent: `wiki_dream` (trả `weak_ties`, `forgotten_sources`, `low_coverage`, `hint`).
- CLI: `sb wiki dream [--write-insights N] [--out file]`.