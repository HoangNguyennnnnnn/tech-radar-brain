---
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-08-17'
---

# Hệ thống Quản lý Tri thức Cá nhân và Công nghệ RAG — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ thống Quản lý Tri thức Cá nhân và Công nghệ RAG]] · 3 nguồn · 🗓 2026-08-16

## Tổng hợp đầy đủ

- **Đồ thị tri thức cá nhân**: `Atomic` tự động chia nhỏ (chunking), nhúng (embedding) và gắn thẻ các ghi chú Markdown dựa trên độ tương đồng ngữ nghĩa. Người dùng có thể khám phá tri thức trên một canvas tương tác 2D, tạo các bài viết wiki tự động có trích dẫn nguồn, hoặc trò chuyện với Agent qua giao diện RAG.
- **Phân tích tài liệu cục bộ**: `LiteParse` cung cấp giải pháp phân tích [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]] gọn nhẹ, tích hợp [[Radar — Tự động hóa & Trích xuất dữ liệu (OCR-Media)|OCR]] Tesseract và hỗ trợ kết nối với các máy chủ OCR khác (EasyOCR, PaddleOCR). Nó có khả năng phát hiện độ phức tạp của tài liệu để quyết định định tuyến xử lý, đồng thời tạo ảnh chụp màn hình trang cho các Agent LLM. Đối với các tài liệu phức tạp hơn, dự án khuyến nghị chuyển sang LlamaParse trên đám mây.
- **Hạ tầng RAG doanh nghiệp**: `RAGFlow` cung cấp các mẫu Agent dựng sẵn giúp doanh nghiệp chuyển đổi dữ liệu phức tạp thành hệ thống AI có độ chính xác cao. Hệ thống hỗ trợ DeepSeek v4, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]] 3 Pro, bổ sung tính năng '[[Radar — Hệ sinh thái AI Agent & Công cụ hỗ trợ|Memory]]' cho Agent và cung cấp kỹ năng RAGFlow chính thức trên OpenClaw.

## Nguồn (3)
- [[2026-08-14_radar_kenforthewinatomic|kenforthewin/atomic]] · [link](https://github.com/kenforthewin/atomic)
- [[2026-08-13_radar_run-llamaliteparse|run-llama/liteparse]] · [link](https://github.com/run-llama/liteparse)
- [[2026-08-13_radar_infiniflowragflow|infiniflow/ragflow]] · [link](https://github.com/infiniflow/ragflow)

## Liên quan
- [[Radar — Công cụ Năng suất và Quản lý tri thức cá nhân]]