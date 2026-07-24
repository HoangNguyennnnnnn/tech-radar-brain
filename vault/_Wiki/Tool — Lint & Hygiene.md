---
source_count: 2
sources:
- '[[2026-06-20_GitHub_-_SingggggYeeawesome-llm-knowledg|2026-06-20 GitHub - SingggggYeeawesome-llm-knowledg]]'
- '[[2026-06-20_gist_LLM_Wiki_2|2026-06-20 gist LLM Wiki 2]]'
status: evergreen
tags:
- type/guide
- domain/dev
type: guide
updated: '2026-07-24'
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


**Tool — Lint & Hygiene** (bao gồm các công cụ thuộc nhóm **[[Knowledge base]] Linting**) là tập hợp các giải pháp tự động kiểm tra tính nhất quán, phát hiện liên kết hỏng, tìm kiếm trang mồ côi (orphan pages), kiểm tra thuật ngữ không đồng nhất và xác định các lỗ hổng bao phủ (coverage gaps) trong các [[Knowledge base|cơ sở tri thức]] định dạng Markdown.

Các công cụ tiêu biểu trong danh mục này bao gồm:
- **`kb-lint`**: Công cụ linter chuyên dụng cho các markdown [[Knowledge base]] theo mô hình wiki.
- **`Markdownlint`** & **`Obsidian Linter`**: Các trình kiểm tra phong cách và định dạng, giúp ép buộc quy chuẩn trình bày đồng bộ trên toàn bộ vault.
- **`markdown-link-check`**: Quét và kiểm tra toàn bộ các siêu liên kết trong tệp Markdown nhằm phát hiện liên kết chết.
- **`Vale`**: Trợ lý kiểm tra văn phong (prose linter) mang phong cách kiểm tra mã nguồn vào văn bản tự nhiên, hỗ trợ thiết lập quy tắc tùy chỉnh.

Việc duy trì vệ sinh dữ liệu thông qua các công cụ này giúp đảm bảo hệ thống [[LLM Wiki Pattern by Andrej Karpathy]] luôn sạch sẽ, tối ưu hóa hiệu suất cho [[AI Agent]] và các thuật toán tìm kiếm.


- Type: Maintenance Tool / Quality Control
- Aliases: `Lint operation`, `Wiki health-check`, `Kiểm tra lỗi wiki`
- Summary: Thao tác kiểm tra sức khỏe giúp LLM phát hiện mâu thuẫn, thông tin lỗi thời và trang mồ côi trong wiki.