---
source_count: 1
sources:
- '[[2026-06-21|2026-06-21]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Templater Daily Note Date Function

- Type: Technical Feature / Templater Syntax
- Summary: Hàm ngày tháng động `tp.date.now("YYYY-MM-DD dddd")` của [[Obsidian (software)|Obsidian]] Templater plugin dùng để tạo tiêu đề Daily Note tự động bao gồm cả ngày tháng và thứ trong tuần.
- Aliases: tp.date.now, Templater Date Function, Daily Note Date Syntax

Trong [[Obsidian (software)]], hệ thống [[Hướng dẫn — Vận hành note hằng ngày (mẫu + quy trình)]] sử dụng hàm ngày tháng động `tp.date.now("YYYY-MM-DD dddd")` của plugin Templater để tự động tạo tiêu đề Daily Note. 

Định dạng tiêu đề mặc định được quy định là `"YYYY-MM-DD dddd"`, trong đó cấu trúc bao gồm cả ngày tháng năm chuẩn và thứ trong tuần tương ứng (ví dụ: `2026-06-21 Sunday`).