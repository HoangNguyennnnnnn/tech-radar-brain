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

# Obsidian Web Clipper và Công cụ Nạp nguồn LLM Wiki

- **Type:** Browser Extension / Ingestion Tool
- **Summary:** Tiện ích mở rộng trình duyệt Chrome hỗ trợ thu thập trang web, tài liệu PDF, đồng thời tích hợp trực tiếp với hệ thống [[LLM Wiki App (lucasastorian)]] thông qua Model Context Protocol (MCP).
- **Aliases:** Chrome extension, Web Clipper LLM Wiki

## Cơ chế Hoạt động và Tích hợp Chế độ Cục bộ
[[Obsidian Web Clipper]] phiên bản tích hợp trong hệ sinh thái LLM Wiki cho phép người dùng cắt (clip) trực tiếp nội dung các trang web, tài liệu PDF, đồng thời để lại các ghi chú/bình luận hiển thị trực tiếp cho [[Claude]] thông qua giao thức Model Context Protocol (MCP).
- Khi công tắc chuyển đổi (toggle) được cài đặt ở chế độ **Local mode**, tiện ích sẽ trỏ trực tiếp tới địa chỉ `http://localhost:8000`.
- Thư mục đích mặc định để lưu trữ mọi nội dung được thu thập thông qua tiện ích mở rộng này là đường dẫn `/webclipper/`.

## Khả năng Đa định dạng và Xử lý Tài liệu
Hệ thống hỗ trợ lập chỉ mục hàng loạt đa dạng định dạng tệp mà không làm di chuyển hay tải tệp gốc lên các máy chủ độc hại, đảm bảo tính riêng tư tuyệt đối:
- **Tài liệu văn bản và bảng tính:** Markdown, Word (`.doc`, `.docx`), PowerPoint (`.ppt`, `.pptx`), Excel (`.xlsx`).
- **Tài liệu định dạng tĩnh và đồ họa:** Tệp PDF (kết hợp `MISTRAL_API_KEY` để tăng độ chính xác OCR bố cục phức tạp), cùng các định dạng hình ảnh khác nhau.
- **Trực quan hóa:** Hỗ trợ hiển thị trực tiếp các biểu đồ dạng đồ họa vector SVG và sơ đồ Mermaid ngay bên trong giao diện wiki.

---

## Liên quan
- [[Obsidian (software)]]
- [[LLM Wiki Compiler]]
- [[Công cụ và Thực thi LLM Wiki]]
- [[LLM Wiki Operations & System Tools]]