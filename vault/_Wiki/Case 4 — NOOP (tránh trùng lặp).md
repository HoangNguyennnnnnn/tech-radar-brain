---
type: guide
source_count: 1
sources:
- '2026-06-21'
status: evergreen
tags:
- type/guide
- domain/dev
- case
updated: '2026-10-03'
---

# Case 4 — NOOP (tránh trùng lặp)

> [[Tool — Memory Evolution (tổng quan)]] · trước: [[Case 3 — Re-ingest (ghi đè trang của nguồn)]] · sau: [[Case 5 — Mâu thuẫn (thông tin trái nhau)]]

## Tình huống
Thông tin định ghi **đã có sẵn** trong trang → ghi nữa chỉ làm phình trang vô ích.

## Phát hiện & xử lý — `resolve_action`
Khi title trùng, so chuẩn hoá khoảng trắng/hoa-thường (`_norm_text`): nếu body mới **nằm trong**
body cũ → `{"action": "noop"}` → bỏ qua, không ghi.

## Ví dụ thật (demo)
```
resolve_action (nội dung 'GraphRAG dùng cho QA doanh nghiệp.' đã có sẵn):
  {'action': 'noop', 'target': 'GraphRAG'}
```

## Hai lớp NOOP
1. **Mức nguồn** (Idempotency gate): `_src_hash` + ledger → nguồn không đổi thì cả [[Tool — Ingest & WiCER|ingest]] bị skip.
2. **Mức khái niệm** (`resolve_action`): từng trang ứng viên trùng nội dung → noop.

## Hàm & file
`wiki.resolve_action` + `wiki._norm_text` (`wiki.py`). Đây là phần "NOOP" trong bộ ADD/UPDATE/DELETE/NOOP
của [[Mem0]].

## Cập nhật [2026-07-24]

Hôm nay không ghi nhận thông tin mới hoặc nội dung thay đổi nào trong nguồn nhật ký (`2026-06-21 Daily Note`), do đó hệ thống áp dụng nguyên tắc Case 4 — NOOP (tránh trùng lặp) để bảo toàn trạng thái hiện tại của [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]] (Karpathy) mà không tạo ra các bản ghi thừa hoặc ghi đè không cần thiết.

Liên kết hệ thống:
- [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]] (Karpathy)
- [[Tool — Capture (nạp nguồn)]]