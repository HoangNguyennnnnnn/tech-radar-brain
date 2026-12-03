---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-03
---

# Công cụ trích xuất, tải và phân tích đa phương tiện — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ trích xuất, tải và phân tích đa phương tiện]] · 6 nguồn · 🗓 2026-09-03

## Tổng hợp đầy đủ

- **Trích xuất dữ liệu web và tài liệu cho LLM**:
  - `Firecrawl` (43): API bối cảnh web mã nguồn mở hỗ trợ tìm kiếm, cào dữ liệu (scrape) và tương tác với web ở quy mô lớn. Chuyển đổi các trang web (kể cả trang nặng JavaScript) thành Markdown sạch hoặc JSON có cấu trúc cho LLM. Hỗ trợ vượt proxy, xử lý giới hạn tốc độ và cào các tệp PDF/DOCX trực tuyến.
  - `pdf-inspector` (22): Thư viện Rust tốc độ cao (phát triển bởi Firecrawl) giúp phân loại và trích xuất văn bản từ [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]]. Có khả năng phát hiện [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]] dạng quét (scanned) hay dạng văn bản (text-based) trong vòng 10-50ms để đưa ra quyết định định tuyến [[Radar — Tự động hóa & Trích xuất dữ liệu (OCR-Media)|OCR]] thông minh, giúp bỏ qua dịch vụ OCR đắt đỏ cho khoảng 54% tài liệu không cần thiết. Hỗ trợ chuyển đổi sang Markdown giữ nguyên định dạng bảng biểu, danh sách và phông chữ CID.
- **Xử lý và tải đa phương tiện**:
  - `Claude-watch` (26): Kỹ năng (skill) cho phép Claude "xem" video bằng cách trích xuất khung hình dựa trên sự thay đổi cảnh (scene-change) thông qua ffmpeg thay vì trích xuất định kỳ theo thời gian. Kết hợp Whisper để lấy bản dịch phụ đề và tự động lưu báo cáo phân tích vào Obsidian vault.
  - `yt-dlp` (27) & `ReClip` (19): `yt-dlp` là công cụ dòng lệnh tải video/audio mạnh mẽ hỗ trợ hàng ngàn trang web. `ReClip` là giao diện web tự lưu trữ (self-hosted) gọn nhẹ viết bằng Python/Flask bọc quanh `yt-dlp`, hỗ trợ tải hàng loạt, chọn độ phân giải và tách nhạc MP3.
  - `Invidious` (24): Giao diện thay thế (alternative front-end) mã nguồn mở cho YouTube, không quảng cáo, không theo dõi, không yêu cầu JavaScript và không sử dụng API chính thức của YouTube.

---

## Nguồn (6)
- [[2026-09-03_radar_averyganreclip|averygan/reclip]] · [link](https://github.com/averygan/reclip)
- [[2026-09-03_radar_firecrawlpdf-inspector|firecrawl/pdf-inspector]] · [link](https://github.com/firecrawl/pdf-inspector)
- [[2026-09-03_radar_iv-orginvidious|iv-org/invidious]] · [link](https://github.com/iv-org/invidious)
- [[2026-09-01_radar_taoufik123-collabclaude-watch|taoufik123-collab/claude-watch]] · [link](https://github.com/taoufik123-collab/claude-watch)
- [[2026-09-01_radar_yt-dlpyt-dlp|yt-dlp/yt-dlp]] · [link](https://github.com/yt-dlp/yt-dlp)
- [[2026-09-01_radar_firecrawlfirecrawl|firecrawl/firecrawl]] · [link](https://github.com/firecrawl/firecrawl)