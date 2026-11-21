---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-13'
---

# Công cụ Tiện ích & Chuyển đổi dữ liệu hỗ trợ AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Tiện ích & Chuyển đổi dữ liệu hỗ trợ AI]] · 4 nguồn · 🗓 2026-09-11

## Tổng hợp đầy đủ

- **Google [[Radar — Công cụ Tiện ích & Chuyển đổi dữ liệu hỗ trợ AI|Magika]]**: Công cụ nhận diện định dạng tệp tin dựa trên học sâu, đạt độ chính xác trung bình 99% trên tập dữ liệu thử nghiệm 100 triệu mẫu thuộc hơn 200 loại nội dung. Magika được Google sử dụng ở quy mô lớn để quét an toàn cho Gmail, Google Drive và Safe Browsing. Công cụ có sẵn dưới dạng CLI viết bằng Rust, thư viện Python và các liên kết cho JS/Java.
- **Microsoft MarkItDown**: Tiện ích Python gọn nhẹ giúp chuyển đổi các định dạng văn bản, bảng biểu, hình ảnh (OCR), âm thanh (transcription) và thậm chí cả trang web hoặc video YouTube thành định dạng Markdown sạch. Mục tiêu chính là giữ lại cấu trúc tài liệu quan trọng (tiêu đề, danh sách, bảng) để các mô hình ngôn ngữ lớn dễ dàng phân tích và xử lý.
- **Koharu**: Trình dịch manga local-first viết bằng Rust. Quy trình làm việc khép kín bao gồm: phát hiện vùng văn bản/bong bóng thoại, chạy [[Radar — Tự động hóa & Trích xuất dữ liệu (OCR-Media)|OCR]] đa mô hình, dịch thuật qua [[Radar — Tối ưu hóa và Hiệu suất LLM cục bộ|LLM cục bộ]] ([[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|GGUF]]) hoặc API đám mây, sử dụng thuật toán inpainting để xóa chữ gốc và tái tạo lại tranh vẽ, cuối cùng là tự động dàn trang (layout) chữ dịch và xuất file PSD nhiều lớp.
- **LogoCreator**: Ứng dụng web xây dựng trên Next.js và Tailwind CSS, cho phép người dùng tạo logo chất lượng cao mà không cần tài khoản. Hệ thống sử dụng mô hình FLUX.2 pro cho việc tạo ảnh gốc và FLUX.1 Kontext cho các thao tác chỉnh sửa chi tiết.

---

## Nguồn (4)
- [[2026-09-11_radar_googlemagika|google/magika]] · [link](https://github.com/google/magika)
- [[2026-09-09_radar_microsoftmarkitdown|microsoft/markitdown]] · [link](https://github.com/microsoft/markitdown)
- [[2026-09-09_radar_koharu-rskoharu|koharu-rs/koharu]] · [link](https://github.com/koharu-rs/koharu)
- [[2026-09-09_radar_Nutlopelogocreator|Nutlope/logocreator]] · [link](https://github.com/Nutlope/logocreator)

## Liên quan
- [[Radar — Công cụ Phát triển Phần mềm & Tiện ích Mã nguồn mở]]
- [[Radar — Khoa học, Di truyền học & Công cụ Tìm kiếm Observability]]