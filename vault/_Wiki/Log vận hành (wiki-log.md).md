---
source_count: 2
sources:
- '[[2026-07-24_How_to_Build_Karpathys_LLM_Wiki_The_Comp|2026-07-24 How to Build Karpathys
  LLM Wiki The Comp]]'
- '[[2026-06-20_gist_LLM_Wiki_2|2026-06-20 gist LLM Wiki 2]]'
status: draft
summary: Tệp nhật ký dạng append-only ghi lại lịch sử thay đổi, thao tác ingest, cập
  nhật trang và các mâu thuẫn tri thức trong hệ thống LLM Wiki.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: ["Append-only log", "Nhật ký vận hành"]
---

# Log vận hành (wiki-log.md)

File ghi chép theo dạng tuần tự (append-only) mọi thay đổi, thao tác ingest, cập nhật trang và mâu thuẫn phát sinh trong wiki.

`wiki/log.md` là tệp nhật ký ghi lại toàn bộ lịch sử thay đổi của hệ thống [[LLM Wiki Pattern by Andrej Karpathy]]. Mỗi dòng hoặc khối trong log lưu vết thời gian và chi tiết về các tệp nguồn được nạp, các trang wiki bị ảnh hưởng, cũng như các cảnh báo mâu thuẫn tri thức được phát hiện trong quá trình [[Ba thao tác cốt lõi trong LLM Wiki|Lint]]. File này cung cấp khả năng kiểm toán minh bạch cho toàn bộ hệ thống tri thức.

## Liên quan
- [[Wiki Compiler]]
- [[Wiki Compiler Implementations (Insight)]]
- [[Git Version Control for Wikis]]
- [[Purpose.md — Linh hồn của Wiki]]
- [[LLM Wiki App (lucasastorian)]]
- [[Wiki Index]]
- [[Wiki Log]]
- [[Index (wiki-index.md)]]

Tệp log.md ghi lại lịch sử chuỗi thời gian append-only của mọi thao tác wiki gồm ingest, query và lint pass.