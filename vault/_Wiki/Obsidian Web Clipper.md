---
type: concept
source_count: 2
sources:
- '[[2026-06-20_llm-wiki_GitHub|2026-06-20 llm-wiki GitHub]]'
- '[[2026-06-20_GitHub_-_lucasastorianllmwiki_Open_Sourc|2026-06-20 GitHub - lucasastorianllmwiki
  Open Sourc]]'
status: draft
tags:
- type/concept
updated: '2026-09-18'
summary: Tiện ích mở rộng trình duyệt giúp chuyển đổi trang web thành định dạng Markdown
  để nạp nguồn cho hệ thống LLM Wiki.
aliases: ["Obsidian Web Clipper và Công cụ Nạp nguồn LLM Wiki", "Web Clipper LLM Wiki"]
---

# Obsidian Web Clipper

Tiện ích mở rộng trình duyệt giúp chuyển đổi trang web thành markdown phục vụ nạp nguồn LLM Wiki.

Obsidian Web Clipper là một tiện ích mở rộng trình duyệt chuyên dụng (Obsidian Web Clipper) đóng vai trò là cầu nối quan trọng trong việc đưa các tài liệu từ web vào [[Raw sources]] của hệ thống [[LLM Wiki Pattern by Andrej Karpathy]]. Bằng cách tự động hóa quy trình chuyển đổi các bài báo, tài liệu trực tuyến thành định dạng markdown chuẩn hóa, công cụ này giúp đơn giản hóa bước đầu tiên trong chu trình xử lý tri thức cá nhân.

## Liên quan
- [[Obsidian (software)]]
- [[Git Version Control for Wikis]]
- [[LLM Wiki Compiler]]
- [[LLM Wiki Operations & System Tools]]

## Cập nhật [2026-09-18]

Tiện ích mở rộng trình duyệt Chrome hỗ trợ thu thập trang web, tài liệu PDF, đồng thời tích hợp trực tiếp với hệ thống [[LLM Wiki App (lucasastorian)]] thông qua Model Context Protocol (MCP).

## Cơ chế Hoạt động và Tích hợp Chế độ Cục bộ
Obsidian Web Clipper phiên bản tích hợp trong hệ sinh thái LLM Wiki cho phép người dùng cắt (clip) trực tiếp nội dung các trang web, tài liệu PDF, đồng thời để lại các ghi chú/bình luận hiển thị trực tiếp cho Claude thông qua giao thức Model Context Protocol (MCP).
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