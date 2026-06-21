---
type: guide
tags: [type/guide, domain/dev]
status: evergreen
updated: 2026-06-21
source_count: 0
sources: []
---

# Tool — Lint & Hygiene

> Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. File: `wiki.py` → `lint` (`LintReport`).

## 9 nhóm kiểm tra
| Nhóm | Ý nghĩa |
|---|---|
| `orphans` | Trang không có inbound link (loại `moc`/`guide`) |
| `broken_links` | wikilink trỏ trang không tồn tại (kể cả note thô) |
| `stale` | `updated` quá cũ (mặc định > 120 ngày) |
| `missing_frontmatter` | Thiếu `type`/`updated` |
| `missing_xrefs` | Nhắc tên trang khác nhưng chưa link (quét O(n) bằng 1 regex alternation) |
| `missing_pages` | Khái niệm bị nhắc ≥ 2 lần nhưng chưa có trang |
| `contradictions` | Có **cờ thật** `[!warning]`/`⚠️ Mâu thuẫn` (không phải mọi lần nhắc chữ) |
| `unreviewed_writeback` | Trang `type=note` + `status=draft` (AI tự viết, chờ duyệt) |
| `untraceable_sources` | Nguồn là URL **không có bản capture** trong `00_Inbox` |

## Ba lớp chống ảo giác tích luỹ (D1/D2/D4)
- **D1 — gắn cờ**: trang nghi ảo giác → callout `> [!warning] Chưa kiểm chứng` + `status: unverified`
  (KHÔNG xoá → giữ provenance; lịch sử ở git).
- **D2 — source audit** (`untraceable_sources`): so `sources:` (URL) với `source:` của note đã capture.
  URL không có bản capture → "provenance đáng ngờ".
- **D4 — coverage gate**: `coverage_label(source_count)` (high≥5/medium≥2/low=1/unsourced) hiện ở
  `index.md`; `answer()` không dùng trang unsourced làm căn cứ.

## Trang điều hướng (`_NAV_TYPES = {moc, guide}`)
Trang `moc`/`guide` bị **loại** khỏi orphan / weak-tie / coverage → tài liệu hướng dẫn không gây nhiễu lint.

## Đo lường (`measure`)
`sb wiki measure --report` → tỷ lệ tái dùng (inbound link), recall, latency → `docs/measurement-report.md`.

## Dùng
- Agent: `wiki_lint` (trả đủ 9 nhóm).
- CLI: `sb wiki lint` · `sb wiki measure --report`.
