---
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_atomicstratallm-wiki-compiler_T|2026-06-20 GitHub - atomicstratallm-wiki-compiler
  T]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Mô tả công cụ LLM Wiki Compiler, các phiên bản phát hành, hệ thống lệnh và tích hợp SDK trong hệ sinh thái LLM Wiki."
aliases: ["llmwiki", "llm-wiki-compiler package"]
---

# llmwiki (Compiler và Hệ sinh thái)

Trang này mô tả chi tiết về công cụ [[LLM Wiki Compiler]], các phiên bản phát hành, các loại trang được trích xuất cũng như hệ thống lệnh và tích hợp hệ sinh thái xoay quanh [[LLM Wiki Pattern by Andrej Karpathy]].

## Các Phiên bản Phát hành và Tính năng Cốt lõi
Trình biên dịch llmwiki trích xuất các khái niệm và tự động sinh ra 4 loại trang phân biệt rõ ràng: **concept**, **entity**, **comparison** và **overview**. Các mốc phát triển quan trọng bao gồm:
- **Phiên bản v0.11.0:** Phát hành tính năng truy cập qua MCP và SDK nội tiến (in-process SDK) đến chu trình khép kín của Open Knowledge Format.
- **Phiên bản v0.12.0:** Tích hợp tính năng nhúng hàng loạt (batch embedding) dành cho quá trình biên dịch và biên dịch song song.

## Các Lệnh Quản lý và Tích hợp Cấu hình
Gói phần mềm có thể cài đặt toàn cục bằng lệnh `npm install -g llm-wiki-compiler`. Ngoài ra, thư viện hỗ trợ hàm SDK `createWiki({ root })` cho phép thực thi các thao tác wiki trực tiếp bằng TypeScript mà không cần gọi lệnh qua terminal.

Các tham số và lệnh vận hành tiêu chuẩn:
- **Nhập phiên làm việc:** Lệnh `llmwiki ingest-session <path>` dùng để nhập các phiên làm việc đã xuất từ Claude, Codex hoặc Cursor vào thư mục `sources/`.
- **Sửa chữa tri thức cũ:** Lệnh `llmwiki refresh --stale` giúp khôi phục các tri thức đã thay đổi mà không cần biên dịch lại các nguồn mới không liên quan.
- **Đánh giá chất lượng:** Lệnh `llmwiki eval --suite fast|full` đo lường chất lượng wiki và khả năng hỗ trợ trích dẫn tùy chọn.
- **Khởi Chạy Máy chủ MCP:** Lệnh `llmwiki serve --root <dir>` khởi động Model Context Protocol server.
- **Xuất dữ liệu OKF:** Lệnh `llmwiki export --target okf` xuất các wiki đã biên dịch. Bridge `@atomicmemory/llmwiki` cho phép nhập dữ liệu xuất ra qua `llmwiki export --target json --project-id <id>` làm bản ghi bộ nhớ bền vững.

## Cấu hình Nhà cung cấp LLM và Đồng thời (Concurrency)
Nhà cung cấp mặc định của công cụ là **Anthropic**, sử dụng biến môi trường `ANTHROPIC_API_KEY` hoặc `ANTHROPIC_AUTH_TOKEN` để xác thực. Người dùng cũng có thể chuyển đổi sang các nhà cung cấp khác:
- **GitHub Copilot:** Yêu cầu cấu hình `LLMWIKI_PROVIDER=copilot` và `GITHUB_TOKEN=$(gh auth token)`.
- **Ollama:** Yêu cầu cấu hình `LLMWIKI_PROVIDER=ollama` và `OLLAMA_HOST`.
- **OpenAI-compatible:** Yêu cầu cấu hình `LLMWIKI_PROVIDER=openai` và `OPENAI_API_KEY`.

Quá trình chạy trích xuất khái niệm và sinh trang song song được thực hiện đồng thời dưới giới hạn cấu hình thông qua cờ `--concurrency` hoặc biến môi trường `LLMWIKI_COMPILE_CONCURRENCY`.

| Biến môi trường / Cờ | Mô tả chức năng |
| :--- | :--- |
| `ANTHROPIC_API_KEY` / `ANTHROPIC_AUTH_TOKEN` | Xác thực nhà cung cấp mặc định Anthropic |
| `LLMWIKI_PROVIDER` | Chọn nhà cung cấp LLM (`copilot`, `ollama`, `openai`) |
| `LLMWIKI_COMPILE_CONCURRENCY` / `--concurrency` | Kiểm soát giới hạn chạy đồng thời quá trình biên dịch |
| `--target okf` / `--target json` | Định dạng mục tiêu khi xuất dữ liệu wiki |

## Liên quan
- [[LLM Wiki API & Local Server]]
- [[Claude Code]]
- [[ussumantllm-wiki-compiler-github-repository]]
- [[Hệ sinh thái Công cụ Quản lý Tri thức và Hỗ trợ Lập trình LLM]]
- [[Understand-Anything]]
- [[Triển khai Thực tế và Hệ sinh thái LLM Wiki]]
- [[Wiki Compiler]]
- [[Công cụ và Thực thi LLM Wiki]]
- [[atomicstrata-llm-wiki-compiler]]