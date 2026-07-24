---
source_count: 2
sources:
- 00_Inbox/2026-06-20_GitHub_-_lucasastorianllmwiki_Open_Sourc.md
- '[[2026-06-20_GitHub_-_lucasastorianllmwiki_Open_Sourc|2026-06-20 GitHub - lucasastorianllmwiki
  Open Sourc]]'
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
---

# LLM Wiki App (lucasastorian)

- **Type:** Software Implementation / Tool
- **Summary:** Triển khai mã nguồn mở của [[LLM Wiki Pattern by Andrej Karpathy]] do `lucasastorian/llmwiki` phát triển (giấy phép Apache 2.0), tích hợp giao diện Next.js, hệ thống [[VaultFS]], và công cụ CLI để quản lý tri thức cục bộ.
- **Aliases:** lucasastorian/llmwiki, llmwiki repository, LLM Wiki web app

## Tổng quan Mã nguồn và Thống kê Dự án
Kho lưu trữ `lucasastorian/llmwiki` là hiện thực hóa phổ biến của [[Hướng dẫn xây dựng LLM Wiki theo Andrej Karpathy]]. Tính đến các số liệu mới nhất, dự án đạt được:
- **1.2k** stars và **187** forks trên nền tảng GitHub.
- Tổng cộng **151** commits kể từ khi khởi tạo.
- Cấu trúc ngôn ngữ lập trình của mã nguồn bao gồm **54.7%** Python và **42.7%** TypeScript.
- Phiên bản ứng dụng web từ xa miễn phí được cung cấp tại tên miền `llmwiki.app`.

## Yêu cầu Hệ thống và Môi trường Vận hành
Để vận hành mã nguồn cục bộ, hệ thống yêu cầu các thành phần phần mềm chuẩn xác:
- **Python:** Phiên bản `3.11` hoặc cao hơn.
- **Node.js:** Phiên bản `20` hoặc cao hơn cho các thành phần web/giao diện LLM Wiki App (lucasastorian).
- **MISTRAL_API_KEY:** Biến môi trường tùy chọn giúp kích hoạt tính năng OCR chất lượng cao, chuyên xử lý bảng biểu và bố cục phức tạp trong các tệp PDF.
- **LibreOffice:** Thành phần tùy chọn phục vụ việc bóc tách nội dung từ các định dạng tài liệu văn phòng Microsoft Word và PowerPoint.

## Kiến trúc Thư mục và [[VaultFS]]
Khi khởi chạy trong một thư mục nguồn bất kỳ, LLM Wiki App (lucasastorian) chỉ thêm chính xác hai mục dữ liệu nhằm giữ sạch không gian làm việc: thư mục `wiki/` và thư mục ẩn `.llmwiki/`.
- Thư mục `.llmwiki/` chứa cơ sở dữ liệu tìm kiếm cục bộ bằng SQLite có tên `index.db` kết hợp cùng bộ nhớ cache chứa các artifact đã trích xuất.
- **[[VaultFS]]** đóng vai trò là tầng trừu tượng hóa lưu trữ (storage abstraction), cho phép các thao tác wiki vận hành mượt mà trên cả hai kiến trúc backend: mô hình `SQLite-plus-filesystem` (cục bộ) hoặc mô hình `Postgres-plus-S3` (quy mô doanh nghiệp).

| Thành phần Backend | Công nghệ Lưu trữ | Đặc điểm Triển khai |
| :--- | :--- | :--- |
| **Local Mode** | SQLite + Filesystem (`.llmwiki/index.db`) | Thích hợp cho cá nhân, chạy trực tiếp trên máy trạm qua CLI |
| **Enterprise Mode** | Postgres + S3 | Phục vụ hệ thống phân tán, lưu trữ lượng lớn dữ liệu đám mây |

## Công cụ Giao tiếp và Tác vụ CLI
Hệ thống cung cấp giao diện dòng lệnh (CLI) mạnh mẽ để tương tác trực tiếp với không gian nghiên cứu của người dùng:
- Lệnh khởi tạo workspace và mở ứng dụng web trên `localhost:3000`: 
  `./llmwiki open ~/research`
- Lệnh biên tập lại toàn bộ chỉ mục tìm kiếm và cache từ tệp nguồn gốc:
  `./llmwiki reindex ~/research`

[[Claude]] và các agent tương tác thông qua tập hợp các công cụ chuyên dụng bao gồm: `guide`, `list_knowledge_bases`, `search`, `read`, `create`, `edit`, `append`, `delete`, và `lint`. Đặc biệt, công cụ `delete` được thiết lập cơ chế bảo vệ nghiêm ngặt, ngăn chặn người dùng hoặc AI vô tình xóa bỏ hai tệp cốt lõi là `overview.md` và `log.md`. Các thay đổi thực hiện trong mỗi chu kỳ tự động đều được ghi vắn tắt vào tệp `wiki/log.md`.

---

## Liên quan
- [[LLM Wiki v2 và Các Mở rộng Nâng cao]]
- [[LLM Wiki Compiler]]
- [[ussumantllm-wiki-compiler-github-repository]]
- [[AutoGPT (GitHub Stats and Installation)]]
- [[LLM Wiki App (nashsu)]]
- [[Công cụ và Thực thi LLM Wiki]]
- [[Open-Source LLM Wiki Implementations and Guides]]
- [[LLM Wiki API & Local Server]]