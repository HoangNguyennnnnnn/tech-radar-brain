---
source_count: 1
sources:
- '[[2026-06-21_httpsrawgithubusercontentcomnashsullm_wi|2026-06-21 httpsrawgithubusercontentcomnashsullm
  wi]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Tài liệu kỹ thuật về API, máy chủ HTTP cục bộ, MCP server và cấu hình mạng hỗ trợ các tác vụ tìm kiếm, đọc tệp và duyệt đồ thị trong hệ thống."
aliases: ["API LLM Wiki", "Local Server API", "MCP Server LLM Wiki"]
---

# LLM Wiki API & Local Server

- **Type**: system-component
- **Aliases**: `API LLM Wiki`, `Local Server API`, `MCP Server LLM Wiki`
- Tóm tắt: Tài liệu kỹ thuật về các điểm cuối API, máy chủ HTTP cục bộ, tích hợp MCP server và cấu hình mạng của hệ thống LLM Wiki API & Local Server.

## Cấu hình Mạng và Máy chủ Cục bộ

LLM Wiki API & Local Server tích hợp sẵn LLM Wiki API & Local Server cùng MCP server chạy tại địa chỉ `127.0.0.1:19828` để phục vụ các tác vụ [[Thuật toán — Hybrid Search|tìm kiếm lai]] ([[Thuật toán — Hybrid Search]]), đọc tệp, duyệt đồ thị ([[LLM Wiki Graph & Search Signals]]) và quét lại nguồn gốc ([[Raw sources]]). Ngoài ra, LLM Wiki API & Local Server còn hỗ trợ Local HTTP API hoạt động trên cổng `19827` sử dụng thư viện `tiny_http`.

Bên cạnh đó, dự án mã nguồn mở này còn bao gồm một MCP server chuyên biệt được đặt trong thư mục `mcp-server/`. Để biên dịch thành phần này, người dùng cần thực thi câu lệnh xây dựng `npm run mcp:build`. Để mở rộng năng lực cho [[AI Agent]], kỹ năng tương ứng có thể cài đặt thông qua lệnh `npx skills add https://github.com/nashsu/llm_wiki_skill.git --skill llm_wiki_skill`. Về mặt pháp lý, toàn bộ mã nguồn của dự án được cấp phép theo giấy phép GNU General Public License v3.0.

## Quản lý Tác vụ và Theo dõi Nguồn

Hệ thống quản lý LLM Wiki API & Local Server hỗ trợ hàng đợi tác vụ (Task queue) với khả năng xử lý tối đa 3 tác vụ đồng thời (`3 concurrent tasks`). Đối với các thao tác nạp dữ liệu kéo dài, hệ thống áp dụng thời gian chờ tối đa là 15 phút (`15-minute timeout`). 

Để thu thập thông tin từ trình duyệt, LLM Wiki API & Local Server sử dụng một Chrome Extension chuyên dụng tuân thủ chuẩn Manifest V3. Trình theo dõi clip (Clip watcher) thực hiện cơ chế thăm dò định kỳ mỗi 3 giây (`polls every 3 seconds`) nhằm phát hiện các nội dung clip mới được thu thập.

## Liên quan
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[llmwiki (Compiler và Hệ sinh thái)]]
- [[Open-Source LLM Wiki Implementations and Guides]]