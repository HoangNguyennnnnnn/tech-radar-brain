---
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-03
---

# Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI]] · 4 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

- **Umi-OCR (Bài 29):** Phần mềm OCR offline không cần cài đặt (portable). Tích hợp sẵn engine Rapid-OCR hoặc Paddle-OCR, hỗ trợ chụp màn hình OCR, xử lý [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]] quét thành [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]] hai lớp có thể tìm kiếm, tự động loại bỏ vùng mờ/[[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|watermark]] và có giao diện HTTP API.
- **Mimi (Bài 37):** Công cụ tạo phụ đề dịch nổi trên màn hình khi xem phim, học trực tuyến. Cho phép lấy nguồn âm thanh từ ứng dụng cụ thể, hệ thống hoặc micro. Trên macOS 26/Apple Silicon, Mimi hỗ trợ nhận dạng thoại ([[Radar — Cập nhật Siri và Rủi ro Trì hoãn Tính năng Ghi âm trên Apple|Apple]] Speech) và dịch thuật ([[Radar — Cập nhật Siri và Rủi ro Trì hoãn Tính năng Ghi âm trên Apple|Apple]] Translation) 100% cục bộ không cần API Key.
- **[[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|olmOCR]] (Bài 52):** Bộ công cụ dựa trên VLM (7B parameters) dùng để tuyến tính hóa tài liệu [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]]/PNG/JPEG phức tạp (chứa công thức, bảng biểu, chữ viết tay, bố cục nhiều cột) thành định dạng Markdown chuẩn. Chi phí xử lý dưới $200 USD cho 1 triệu trang.
---
- **Umi-OCR**: Giải pháp OCR ngoại tuyến mạnh mẽ, chạy hoàn toàn cục bộ; hỗ trợ nhận diện văn bản từ hình ảnh, [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]], mã QR với nhiều ngôn ngữ và có khả năng xử lý hàng loạt.
- **[[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|olmocr]]** (của AllenAI): Bộ công cụ chuyên biệt giúp "tuyến tính hóa" (linearize) các tài liệu [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]] phức tạp (chứa bảng biểu, công thức) hoặc hình ảnh thành văn bản thuần túy và định dạng Markdown sạch; tối ưu hóa cho việc tạo dữ liệu huấn luyện hoặc cung cấp ngữ cảnh cho các mô hình ngôn ngữ lớn (LLM).
Xử lý tài liệu phục vụ AI bước vào giai đoạn trích xuất giữ nguyên bố cục (layout-preserving). [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|Datalab]] phát hành **Chandra OCR 2** (55), mô hình OCR tiên tiến có khả năng chuyển đổi hình ảnh, tài liệu [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]] chứa bảng biểu phức tạp, biểu mẫu và chữ viết tay sang [[Radar — Công cụ Năng suất và Quản lý tri thức cá nhân|Markdown]], HTML hoặc [[Radar — Công cụ Xử lý Dữ liệu, Trích xuất và Giao dịch Tự động|JSON]] cho hơn 90 ngôn ngữ. [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|Allen Institute]] for AI cập nhật **[[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|olmOCR]]** (v0.4.0) (24), bộ công cụ tuyến tính hóa [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]] sang [[Radar — Công cụ Năng suất và Quản lý tri thức cá nhân|Markdown]] với chi phí thấp (dưới $200 cho 1 triệu trang), ứng dụng học máy củng cố (RL) để giảm tình trạng ảo giác trên trang trống.
Ở phân khúc ngoại tuyến, **[[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|Umi-OCR]]** (4) cung cấp phần mềm quét chữ chụp màn hình, tách văn bản [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]], quét/tạo mã QR chạy hoàn toàn local không cần internet, tích hợp sẵn các engine Rapid-OCR và Paddle-OCR.
Việc chuẩn bị dữ liệu sạch từ các tài liệu [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]] và hình ảnh là một trong những nút thắt lớn nhất khi huấn luyện LLM hoặc xây dựng hệ thống RAG. Dự án [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|olmocr]] của Allen Institute giải quyết vấn đề này bằng một bộ công cụ chạy trên nền mô hình thị giác-ngôn ngữ (VLM) 7B, hỗ trợ loại bỏ đầu trang/chân trang tự động và sắp xếp văn bản theo thứ tự đọc tự nhiên. Phiên bản v0.4.0 của olmocr đã cải thiện đáng kể điểm số benchmark nhờ dữ liệu tổng hợp và huấn luyện học tăng cường (RL). Ở phân khúc thương mại và hiệu năng cao, Datalab giới thiệu Chandra OCR 2, một mô hình chuyên dụng có khả năng chuyển đổi tài liệu sang HTML/Markdown/JSON với độ chính xác vượt trội. Chandra OCR 2 hỗ trợ hơn 90 ngôn ngữ, nhận diện chữ viết tay xuất sắc, tái dựng chính xác các biểu mẫu (bao gồm cả hộp kiểm - checkbox) và trích xuất sơ đồ kèm chú thích chi tiết. Datalab cung cấp cả nền tảng đám mây đạt chuẩn SOC 2 Type 2 lẫn giải pháp tự lưu trữ (on-premise) cho các doanh nghiệp có nhu cầu xử lý dữ liệu lớn lên tới hàng trăm triệu trang mỗi tuần.

## Nguồn (4)
- [[2026-10-11_radar_hiroi-soraUmi-OCR|hiroi-sora/Umi-OCR]] · [link](https://github.com/hiroi-sora/Umi-OCR)
- [[2026-10-10_radar_yuxinoMimi|yuxino/Mimi]] · [link](https://github.com/yuxino/Mimi)
- [[2026-10-09_radar_allenaiolmocr|allenai/olmocr]] · [link](https://github.com/allenai/olmocr)
- [[2026-10-05_radar_datalab-tochandra|datalab-to/chandra]] · [link](https://github.com/datalab-to/chandra)