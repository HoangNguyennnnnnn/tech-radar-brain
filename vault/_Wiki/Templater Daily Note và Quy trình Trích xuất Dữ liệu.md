---
type: concept
source_count: 1
sources:
- '[[2026-06-21|2026-06-21]]'
status: draft
tags:
- type/concept
updated: '2026-09-19'
summary: Quy tắc cấu hình tiêu đề Daily Note bằng Templater và yêu cầu dữ liệu đầu
  vào cho hệ thống trích xuất tri thức.
aliases:
- Templater Daily Note Date Function
- tp.date.now
- Templater Date Function
- Daily Note Date Syntax
---

# Templater Daily Note và Quy trình Trích xuất Dữ liệu

Quy tắc cấu hình tiêu đề Daily Note sử dụng Templater và yêu cầu dữ liệu đầu vào cho hệ thống trích xuất tri thức.

## Cấu hình Tiêu đề Daily Note
Hệ thống [[Obsidian (software)]] và các [[Hướng dẫn — Vận hành note hằng ngày (mẫu + quy trình)]] tích hợp Templater Daily Note và Quy trình Trích xuất Dữ liệu sử dụng hàm ngày tháng động `tp.date.now("YYYY-MM-DD dddd")` trong tiêu đề Daily Note. 
- Định dạng tiêu đề mặc định được quy định là **"YYYY-MM-DD dddd"**.
- Cấu trúc tiêu đề này bao gồm cả ngày tháng và thứ trong tuần, hỗ trợ tối ưu hóa [[Bản đồ — Quản lý tri thức]] và [[Personal Knowledge Management]].

## Xử lý Nguồn Trống và Yêu cầu Đầu vào
Trong quá trình nạp nguồn qua [[Tool — Capture (nạp nguồn)]] hoặc [[Obsidian Web Clipper]], nguồn `00_Inbox/2026-06-21.md` được xác định là một **template trống** nên không có nội dung cụ thể để [[Entity-Relation Extraction]] hay trích xuất fact. 

Hệ thống yêu cầu dữ liệu đầu vào cụ thể (thông qua văn bản hoặc ghi chú) để thực hiện [[Ingestion Process (LLM Wiki)]] và trả về kết quả theo định dạng JSON chuẩn. Người dùng cần cung cấp nội dung văn bản cụ thể để [[LLM Wiki Compiler]] và các [[Tool — Truy hồi (Search, Query, Ask)]] có thể xử lý chính xác.

## Cập nhật [2026-09-19]

Định dạng tiêu đề mặc định được quy định là `"YYYY-MM-DD dddd"`, trong đó cấu trúc bao gồm cả ngày tháng năm chuẩn và thứ trong tuần tương ứng (ví dụ: `2026-06-21 Sunday`).