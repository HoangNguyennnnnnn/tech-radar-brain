---
type: concept
aliases:
- LLM Wiki Tools and Workflows
- Thực thi LLM Wiki
- Tooling Ecosystem for LLM Wiki
source_count: 1
sources:
- 2026-06-20_gist_LLM_Wiki_2
status: draft
summary: Tổng hợp công cụ, phần mở rộng như Obsidian và quy trình vận hành hệ thống
  tri thức LLM Wiki.
tags:
- type/concept
updated: '2026-10-03'
---

# Công cụ và Thực thi LLM Wiki

Tổng hợp công cụ, phần mở rộng và quy trình triển khai thực tế trong việc xây dựng, quản lý và vận hành hệ thống tri thức LLM Wiki.

## Phần mềm Giao diện và Công cụ Tìm kiếm
Để hiển thị và tương tác với [[Knowledge base|cơ sở tri thức]] [[LLM Wiki Pattern by Andrej Karpathy]], các công cụ sau được áp dụng:
- **[[Obsidian (software)|Obsidian]]**: Được sử dụng như một giao diện người dùng (UI) để đọc và duyệt theo thời gian thực các cập nhật Markdown do LLM agent thực hiện.
  - Trong phần cài đặt của [[Obsidian (software)|Obsidian]] dưới mục *Files and links*, người dùng có thể cấu hình đường dẫn *Attachment folder path* chỉ định đến một thư mục cục bộ như `raw/assets/`.
  - Người dùng có thể gán phím tắt (hotkey) như `Ctrl+Shift+D` cho tính năng *Download attachments for current file*.
  - Tiện ích mở rộng trình duyệt *[[Obsidian Web Clipper]]* giúp chuyển đổi các bài báo web thành định dạng Markdown.
- **[[qmd|qmd]]**: Công cụ tìm kiếm cục bộ cho các file Markdown, kết hợp [[Thuật toán — Hybrid Search|tìm kiếm lai]] (hybrid [[Thuật toán — BM25|BM25]]) và vector search cùng khả năng re-ranking bằng LLM trên thiết bị.
- **[[Awesome LLM Knowledge Bases|llmbase]]**: Ngày 2026-04-04, Hosuke đã xây dựng kho lưu trữ mã nguồn mở `llmbase` với giao diện web React và cơ chế chuỗi mô hình dự phòng (model fallback chains).

## Truy vấn, Hiển thị và Báo cáo (Visualization)
Về mặt xuất dữ liệu và báo cáo ([[Visualization & Output]]):
- **[[Marp]]**: Định dạng bài trình bày dựa trên Markdown, truy cập được thông qua plugin [[Obsidian (software)|Obsidian]] để định dạng câu trả lời truy vấn thành slide và tạo bài thuyết trình từ nội dung wiki.
- **Matplotlib**: Được ứng dụng trong khung LLM Wiki để tạo biểu đồ làm đầu ra cho các truy vấn dữ liệu.
- **[[Dataview]] & Bases**: Plugin [[Dataview]] thực thi các truy vấn trên YAML frontmatter để tạo bảng và danh sách động. Ngày 2026-04-04, ppeirce khuyến nghị nên dùng plugin chính chủ Bases thay vì plugin [[Dataview]].

## Quy trình Thực thi từ Cộng đồng (Community Workflows)
Vào ngày 2026-04-04, nhiều người dùng trong cộng đồng [[Personal Knowledge Management]] đã chia sẻ các thực hành:
- **samflipppy**: Mô tả việc sử dụng một thư mục `.brain` cục bộ chứa các file Markdown như `index.md` để duy trì trạng thái liên tục (persistent state) giữa các phiên làm việc của [[AI Agent]].
- **bhagyeshsp**: Mô tả việc duy trì một thư mục học tập cá nhân với các thư mục con theo chủ đề và file `progress.md` phục vụ các phiên học tập ngắn từ 15 đến 30 phút (learning sprints).
- **logancautrell**: Thiết lập quy trình quản lý tri thức kết hợp giữa trình biên soạn Zed code và [[Obsidian (software)|Obsidian]].

## Thách thức Kỹ thuật và Giải pháp
- **Xử lý hình ảnh trong LLM**: [[Large Language Model|Mô hình ngôn ngữ lớn]] (LLM) không thể đọc trực tiếp tài liệu Markdown chứa hình ảnh chèn sẵn (inline images) trong một lượt đơn (single pass), đòi hỏi văn bản phải được xử lý trước khi xem xét các hình ảnh được tham chiếu. Để khắc phục, jamesalmeida (2026-04-04) đề xuất tạo trước các mô tả hình ảnh chi tiết (detailed image descriptions) cho LLM, giúp mô hình đọc ngữ cảnh văn bản và thị giác trong cùng một lượt.
- **Độ tin cậy của đầu ra cấu trúc**: Gemini thường xuyên thất bại khi sinh đầu ra cấu trúc (structured output), dẫn đến việc phải chuyển đổi từ cơ chế bắt buộc schema của Genkit sang phương pháp phân tích JSON thủ công (manual JSON parsing).

## Liên quan
- [[Tolkien Gateway]]
- [[Hướng dẫn xây dựng LLM Wiki theo Andrej Karpathy]]
- [[LLM Wiki Graph & Search Signals]]
- [[Hệ sinh thái Công cụ Quản lý Tri thức và Hỗ trợ Lập trình LLM]]
- [[LLM Wiki App (nashsu)]]
- [[Obsidian Web Clipper]]
- [[LLM Wiki App (lucasastorian)]]
- [[llmwiki (Compiler và Hệ sinh thái)]]
- [[Triển khai Thực tế và Hệ sinh thái LLM Wiki]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Tài liệu Tích hợp Obsidian, CLI và Công cụ AI 2026]]
- [[Prompt engineering]]
- [[Open-Source LLM Wiki Implementations and Guides]]
- [[LLM Wiki Operations & System Tools]]
- [[Hệ thống Ngữ cảnh, Truy vấn và Tiện ích Mở rộng trong LLM Wiki]]
- [[LLM Wiki API & Local Server]]
- [[Obsidian Web Clipper]]
- [[qmd]]
- [[Schema (LLM Wiki)]]
- [[Wiki layer (LLM Wiki)]]
- [[Cursor (Plan Mode)]]
- [[geetansharora (Team RAG & MCP)]]
- [[Git Version Control for Wikis]]
- [[Dataview]]
- [[Marp]]
- [[Unix tools]]
- [[Wiki Index]]
- [[CLAUDE.md (tệp quy tắc agent)|CLAUDE.md]]
- [[Raw sources]]
- [[Global wiki]]
- [[Kiến trúc ba lớp LLM Wiki]]
- [[LLM Wiki Compiler]]
- [[Synthetic Data & Fine-tuning (Knowledge Bases)]]
- [[AutoGPT]]
- [[Purpose.md — Linh hồn của Wiki]]
- [[VaultFS]]
- [[atomicstrata-llm-wiki-compiler]]
- [[IDE & Viewers]]
- [[LLM Agents & Frameworks]]