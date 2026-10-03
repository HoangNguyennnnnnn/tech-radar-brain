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

> [[Tool — Memory Evolution (tổng quan)]] · trước: [[Case 2 — MERGE (nguồn khác bổ sung)]] · sau: [[Case 4 — NOOP (tránh trùng lặp)]]

## Tình huống
Bạn **sửa nội dung 1 nguồn** rồi [[Tool — Ingest & WiCER|ingest]] lại. Trang nó từng tạo cần được **làm mới**, KHÔNG nên append thành bản trùng lặp.

## Phát hiện
Trang đã tồn tại VÀ `src_link` của nguồn này **đã** nằm trong `sources` của trang — đây là nguồn **chính chủ** của trang.

## Xử lý
`write_page()` ghi đè thân trang bằng bản biên dịch mới, **giữ nguyên** danh sách `sources` cũ (không thêm "## Cập nhật"). → Không nhân đôi nội dung.

## Tại sao tách khỏi Case 2?
- Nguồn **chính chủ** đổi — bản dịch mới *thay thế* bản cũ (hợp lý).
- Nguồn **khác** chạm vào — *tích luỹ* ([[Case 2 — MERGE (nguồn khác bổ sung)]]), vì mỗi nguồn đóng góp góc nhìn riêng.
`_write_pages_evolving` phân biệt bằng cách kiểm tra điều kiện `src_link in existing_sources`.

## Ví dụ thật
Trong `tests/test_integration_memory.py::test_reingest_idempotent_no_duplicate_pages`: re-ingest cùng nguồn — vẫn chỉ 1 file `Topic.md`, **0** mục "## Cập nhật".

## Hàm & file
`wiki._write_pages_evolving` kết hợp với `wiki.write_page` (`wiki.py`). Cùng với ledger hash (Idempotency gate) đảm bảo pipeline chạy theo tính chất **idempotent**.