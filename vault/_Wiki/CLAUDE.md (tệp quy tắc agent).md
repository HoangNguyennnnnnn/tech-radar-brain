---
type: concept
source_count: 2
sources:
- '[[2026-06-20_gist_LLM_Wiki_2|2026-06-20 gist LLM Wiki 2]]'
- '[[2026-07-24_How_to_Build_Karpathys_LLM_Wiki_The_Comp|2026-07-24 How to Build Karpathys
  LLM Wiki The Comp]]'
status: draft
tags:
- type/concept
updated: '2026-09-18'
summary: Tệp cấu hình quy tắc và frontmatter hướng dẫn LLM cách xây dựng và liên kết
  tri thức mới trong wiki.
aliases: ["Schema CLAUDE", "CLAUDE.md", "Claude Config File", "CLAUDE.md Schema"]
---

# CLAUDE.md (tệp quy tắc agent)

Tệp cấu hình quy tắc và frontmatter hướng dẫn LLM cách xây dựng và liên kết tri thức mới trong wiki.

## Liên quan
- [[AgentShield]]
- [[Schema (LLM Wiki)]]
- [[Công cụ và Thực thi LLM Wiki]]
- [[Claude Code]]
- CLAUDE

## Cập nhật [2026-09-18]

Tệp quy tắc chuẩn hóa định hình hành vi của LLM agent, quy định cấu trúc trang, YAML frontmatter và quy trình xử lý.

**Schema CLAUDE.md** là thành phần quan trọng nhất giúp chuyển đổi một LLM thông thường thành một trợ lý quản lý tri thức có kỷ luật trong [[LLM Wiki Pattern by Andrej Karpathy]]. File này định nghĩa rõ:
- Cấu trúc thư mục dự án và nguyên tắc bất biến của tầng nguồn `raw/`.
- Tiêu chuẩn YAML frontmatter (tiêu đề, loại, nguồn, liên kết liên quan, mức độ tin cậy).
- Quy tắc đặt tên file theo định dạng kebab-case và cách dùng wikilinks.
- Chi tiết các bước thực hiện cho [[Ba thao tác cốt lõi trong LLM Wiki|Ingest]], [[Ba thao tác cốt lõi trong LLM Wiki|Query]] và [[Ba thao tác cốt lõi trong LLM Wiki|Lint]].

Tên gọi bắt nguồn từ việc Karpathy sử dụng [[Claude Code]] làm môi trường agent chính, song mô hình này có thể áp dụng trên mọi agent LLM có quyền truy cập tệp.

## Liên quan
- [[Claude Routines và Quy trình Tự động hóa tri thức]]
- [[Schema (LLM Wiki)]]
- CLAUDE
- [[Index (wiki-index.md)]]
- [[Kiến trúc ba lớp LLM Wiki]]
- [[LLM Agents & Frameworks]]