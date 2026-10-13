---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-10-13'
status: draft
source_count: 2
---

# Công nghệ OCR và Số hóa Tài liệu bằng AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ OCR và Số hóa Tài liệu bằng AI]] · 2 nguồn · 🗓 2026-10-09

## Tổng hợp đầy đủ

Việc chuẩn bị dữ liệu sạch từ các tài liệu PDF và hình ảnh là một trong những nút thắt lớn nhất khi huấn luyện LLM hoặc xây dựng hệ thống RAG. Dự án olmocr của Allen Institute giải quyết vấn đề này bằng một bộ công cụ chạy trên nền mô hình thị giác-ngôn ngữ (VLM) 7B, hỗ trợ loại bỏ đầu trang/chân trang tự động và sắp xếp văn bản theo thứ tự đọc tự nhiên. Phiên bản v0.4.0 của olmocr đã cải thiện đáng kể điểm số benchmark nhờ dữ liệu tổng hợp và huấn luyện học tăng cường (RL). Ở phân khúc thương mại và hiệu năng cao, Datalab giới thiệu Chandra OCR 2, một mô hình chuyên dụng có khả năng chuyển đổi tài liệu sang HTML/Markdown/JSON với độ chính xác vượt trội. Chandra OCR 2 hỗ trợ hơn 90 ngôn ngữ, nhận diện chữ viết tay xuất sắc, tái dựng chính xác các biểu mẫu (bao gồm cả hộp kiểm - checkbox) và trích xuất sơ đồ kèm chú thích chi tiết. Datalab cung cấp cả nền tảng đám mây đạt chuẩn SOC 2 Type 2 lẫn giải pháp tự lưu trữ (on-premise) cho các doanh nghiệp có nhu cầu xử lý dữ liệu lớn lên tới hàng trăm triệu trang mỗi tuần.

---

## Nguồn (2)
- [[2026-10-09_radar_allenaiolmocr|allenai/olmocr]] · [link](https://github.com/allenai/olmocr)
- [[2026-10-05_radar_datalab-tochandra|datalab-to/chandra]] · [link](https://github.com/datalab-to/chandra)

## Liên quan
- [[Radar — Công cụ xử lý tài liệu & OCR]]
- [[Radar — Công nghệ OCR và Xử lý Dữ liệu Tài liệu]]