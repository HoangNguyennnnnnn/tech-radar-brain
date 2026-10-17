---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-10-11
---

# Công nghệ OCR và Xử lý Dữ liệu Tài liệu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ OCR và Xử lý Dữ liệu Tài liệu]] · 3 nguồn · 🗓 2026-10-11

## Tổng hợp đầy đủ

Xử lý tài liệu phục vụ AI bước vào giai đoạn trích xuất giữ nguyên bố cục (layout-preserving). [[Radar — Công nghệ OCR và Số hóa Tài liệu bằng AI|Datalab]] phát hành **Chandra OCR 2** (55), mô hình OCR tiên tiến có khả năng chuyển đổi hình ảnh, tài liệu [[Radar — Công cụ xử lý tài liệu & OCR|PDF]] chứa bảng biểu phức tạp, biểu mẫu và chữ viết tay sang [[Radar — Công cụ Năng suất và Quản lý tri thức cá nhân|Markdown]], HTML hoặc [[Radar — Công cụ Xử lý Dữ liệu, Trích xuất và Giao dịch Tự động|JSON]] cho hơn 90 ngôn ngữ. [[Radar — Công nghệ OCR và Số hóa Tài liệu bằng AI|Allen Institute]] for AI cập nhật **olmOCR** (v0.4.0) (24), bộ công cụ tuyến tính hóa [[Radar — Công cụ xử lý tài liệu & OCR|PDF]] sang [[Radar — Công cụ Năng suất và Quản lý tri thức cá nhân|Markdown]] với chi phí thấp (dưới $200 cho 1 triệu trang), ứng dụng học máy củng cố (RL) để giảm tình trạng ảo giác trên trang trống.

Ở phân khúc ngoại tuyến, **[[Radar — Công nghệ OCR và Xử lý Dữ liệu Tài liệu|Umi-OCR]]** (4) cung cấp phần mềm quét chữ chụp màn hình, tách văn bản [[Radar — Công cụ xử lý tài liệu & OCR|PDF]], quét/tạo mã QR chạy hoàn toàn local không cần internet, tích hợp sẵn các engine Rapid-OCR và Paddle-OCR.

---

## Nguồn (3)
- [[2026-10-11_radar_hiroi-soraUmi-OCR|hiroi-sora/Umi-OCR]] · [link](https://github.com/hiroi-sora/Umi-OCR)
- [[2026-10-09_radar_allenaiolmocr|allenai/olmocr]] · [link](https://github.com/allenai/olmocr)
- [[2026-10-05_radar_datalab-tochandra|datalab-to/chandra]] · [link](https://github.com/datalab-to/chandra)