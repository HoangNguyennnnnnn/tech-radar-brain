---
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_lucasastorianllmwiki_Open_Sourc|2026-06-20 GitHub - lucasastorianllmwiki
  Open Sourc]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# 2026-06-20 GitHub - lucasastorianllmwiki Open Sourc

=== PAGE: [[LLM Wiki App (lucasastorian)]]
[[LLM Wiki App (lucasastorian)]] là hiện thực hóa nguồn mở dựa theo [[LLM Wiki Pattern by Andrej Karpathy]], giúp chuyển đổi các tài liệu đọc rời rạc và nghiên cứu thành một [[Personal Knowledge Management|bộ não thứ hai (second brain)]] được bảo trì tự động bởi AI. Dự án này được thiết kế để hoạt động ở ba quy mô khác nhau: cho cá nhân, cho AI ([[AI Agent]]), và cho tổ chức nhằm duy trì trí nhớ tập thể.

== Tính năng chính ==
- **Kết nối qua MCP**: Cho phép tích hợp các ứng dụng tương thích với Model Context Protocol như Claude.ai, Claude Cowork, Claude Code hoặc Codex ([[Hướng dẫn — Lệnh & MCP tools]]).
- **Tiện ích mở rộng Chrome**: Cho phép [[Tool — Capture (nạp nguồn)|cắt (clip) trang web và PDF]], đánh dấu các phần quan trọng và để lại bình luận mà AI có thể nhìn thấy qua MCP.
- **Hỗ trợ tải lên đa dạng**: Xử lý các định dạng Markdown, PowerPoint, PDF, Word, Excel, hình ảnh, v.v.
- **Giao diện Web**: Xây dựng bằng Next.js giúp người dùng duyệt wiki, xem các nguồn gốc, trực quan hóa biểu đồ [[Knowledge Graph]], sơ đồ Mermaid và các biểu đồ trực quan khác.

== Kiến trúc & Vận hành ==
Ứng dụng hỗ trợ hai chế độ chạy chính:
1. **Chế độ cục bộ (Local mode)**: Chạy trực tiếp trên máy cá nhân (`./llmwiki open`), lưu trữ tệp Markdown trong thư mục `wiki/` của workspace và sử dụng SQLite (`index.db`) cho việc tìm kiếm.
2. **Chế độ lưu trữ đám mây (Hosted mode)**: Sử dụng cơ sở dữ liệu PostgreSQL kết hợp với S3.

Thông qua lớp trừu tượng lưu trữ **VaultFS**, các thao tác của AI (đọc, tạo, chỉnh sửa, xóa, kiểm tra [[Tool — Lint & Hygiene|lỗi định dạng]]) hoạt động đồng nhất bất kể backend là tệp cục bộ hay cơ sở dữ liệu đám mây. Dự án cũng hỗ trợ quy trình tự động hóa ban đêm ([[Tool — Dream (Nightly Dreaming)]]) để định kỳ tổng hợp nguồn mới và cập nhật các trang wiki.

== Xem thêm ==
- [[LLM Wiki Pattern by Andrej Karpathy]]
- Model Context Protocol (MCP)
- [[Tool — Capture (nạp nguồn)]]
- [[Tool — Lint & Hygiene]]

## Liên quan
- [[Wiki Log]]
- [[Learning Layers (LLM Wiki)]]
- [[Awesome LLM Knowledge Bases]]
- [[LLM Wiki App (nashsu)]]