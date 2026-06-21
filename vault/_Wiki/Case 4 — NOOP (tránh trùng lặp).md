---
type: guide
tags: [type/guide, domain/dev, case]
status: evergreen
updated: 2026-06-21
source_count: 0
sources: []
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
1. **Mức nguồn** (Idempotency gate): `_src_hash` + ledger → nguồn không đổi thì cả ingest bị skip.
2. **Mức khái niệm** (`resolve_action`): từng trang ứng viên trùng nội dung → noop.

## Hàm & file
`wiki.resolve_action` + `wiki._norm_text` (`wiki.py`). Đây là phần "NOOP" trong bộ ADD/UPDATE/DELETE/NOOP
của [[Mem0]].
