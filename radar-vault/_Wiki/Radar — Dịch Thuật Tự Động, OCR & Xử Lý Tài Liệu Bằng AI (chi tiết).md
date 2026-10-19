---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-10-17
---

# Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI]] · 3 nguồn · 🗓 2026-10-17

## Tổng hợp đầy đủ

- **Umi-OCR (Bài 29):** Phần mềm OCR offline không cần cài đặt (portable). Tích hợp sẵn engine Rapid-OCR hoặc Paddle-OCR, hỗ trợ chụp màn hình OCR, xử lý [[Radar — Công cụ xử lý tài liệu & OCR|PDF]] quét thành [[Radar — Công cụ xử lý tài liệu & OCR|PDF]] hai lớp có thể tìm kiếm, tự động loại bỏ vùng mờ/watermark và có giao diện HTTP API.
- **Mimi (Bài 37):** Công cụ tạo phụ đề dịch nổi trên màn hình khi xem phim, học trực tuyến. Cho phép lấy nguồn âm thanh từ ứng dụng cụ thể, hệ thống hoặc micro. Trên macOS 26/Apple Silicon, Mimi hỗ trợ nhận dạng thoại (Apple Speech) và dịch thuật (Apple Translation) 100% cục bộ không cần API Key.
- **olmOCR (Bài 52):** Bộ công cụ dựa trên VLM (7B parameters) dùng để tuyến tính hóa tài liệu [[Radar — Công cụ xử lý tài liệu & OCR|PDF]]/PNG/JPEG phức tạp (chứa công thức, bảng biểu, chữ viết tay, bố cục nhiều cột) thành định dạng Markdown chuẩn. Chi phí xử lý dưới $200 USD cho 1 triệu trang.

---

## Nguồn (3)
- [[2026-10-11_radar_hiroi-soraUmi-OCR|hiroi-sora/Umi-OCR]] · [link](https://github.com/hiroi-sora/Umi-OCR)
- [[2026-10-10_radar_yuxinoMimi|yuxino/Mimi]] · [link](https://github.com/yuxino/Mimi)
- [[2026-10-09_radar_allenaiolmocr|allenai/olmocr]] · [link](https://github.com/allenai/olmocr)