---
aliases: ["Hermes Agent", "Hermes tự cải thiện", "Nous Hermes Agent"]
source_count: 2
sources:
- '[[2026-06-21_httpsrawgithubusercontentcomnousresearch|Hermes Agent README (GitHub)]]'
- '[[2026-06-21_httpsrawgithubusercontentcomnousresearch|2026-06-21 httpsrawgithubusercontentcomnousresearch]]'
status: review
tags:
- type/entity
type: entity
updated: '2026-07-24'
summary: "Trợ lý AI mã nguồn mở do Nous Research phát triển, hỗ trợ hàng trăm mô hình và tích hợp hệ thống công cụ phong phú."
---

# Hermes Agent

Trợ lý AI mã nguồn mở do [[AI Hermes (Nous Research)]] phát triển, hỗ trợ hàng trăm mô hình, tích hợp nền tảng nhắn tin và hệ thống công cụ phong phú.

## Tổng quan và Kiến trúc Hệ thống

Hermes Agent là một trợ lý AI mã nguồn mở được phát triển bởi [[AI Hermes (Nous Research)]] và được phát hành dưới giấy phép MIT. Hệ thống cung cấp hai điểm truy cập chính: một giao diện dòng lệnh terminal UI thông qua lệnh `hermes` và một cổng giao tiếp nhắn tin (messaging gateway) dành cho các nền tảng bên ngoài. Tài liệu chính thức của hệ thống được lưu trữ tại `hermes-agent.nousresearch.com/docs`, trong khi hướng dẫn nhanh (Quickstart guide) cho phép người dùng cài đặt, thiết lập và bắt đầu cuộc trò chuyện đầu tiên chỉ trong vòng 2 phút.

Về khả năng tích hợp mô hình, hệ thống cung cấp quyền truy cập vào hơn 300 mô hình thông qua Nous Portal và hơn 200 mô hình thông qua OpenRouter. Người dùng cũng có thể cung cấp khóa API riêng cho từng công cụ (per-tool API keys) bất kể cấu hình của cổng (gateway configuration). Bảo mật của hệ thống được quản lý thông qua tài liệu bảo mật riêng, bao gồm các tính năng phê duyệt lệnh (command approval), ghép nối tin nhắn trực tiếp (DM pairing) và cô lập vùng chứa (container isolation).

## Giao diện Tương tác và Các Lệnh Điều khiển

Khi vận hành Hermes Agent, người dùng có thể sử dụng linh hoạt giao diện dòng lệnh hoặc cổng nhắn tin tích hợp với các nền tảng phổ biến như Telegram, Discord, Slack, WhatsApp, Signal, Email và Home Assistant. Cổng nhắn tin được khởi động bằng cách chạy lệnh `hermes gateway setup` theo sau là `hermes gateway start`. Trên các nền tảng nhắn tin, người dùng có thể làm gián đoạn công việc hiện tại bằng cách sử dụng lệnh `/stop` hoặc gửi một tin nhắn mới.

Bảng dưới đây tổng hợp các lệnh điều khiển chính được hỗ trợ trong giao diện của hệ thống:

| Lệnh | Chức năng mô tả |
| :--- | :--- |
| `/new` hoặc `/reset` | Bắt đầu một cuộc trò chuyện mới trong cả giao diện CLI và nhắn tin. |
| `/model [provider:model]` | Cho phép thay đổi mô hình đang hoạt động. |
| `/personality [name]` | Đặt một nhân cách (personality) cụ thể cho [[AI Agent|tác nhân AI]]. |
| `/retry` hoặc `/undo` | Thử lại hoặc hoàn tác lượt tương tác cuối cùng trong cuộc trò chuyện. |
| `/insights [--days N]` | Kiểm tra mức độ sử dụng hoặc ngữ cảnh trong một số ngày cụ thể. |
| `/skills` hoặc `/ ` | Duyệt qua các kỹ năng hiện có. |
| `/platforms`, `/status`, `/sethome` | Kiểm tra trạng thái cụ thể của nền tảng và thiết lập thư mục gốc. |

Ngoài ra, người dùng có thể kiểm tra cấu hình của Cổng Công cụ (Tool Gateway) bất cứ lúc nào thông qua lệnh `hermes portal info`. Cổng Công cụ này được cấu hình theo từng backend riêng lẻ thay vì áp dụng cài đặt toàn cục bật/tắt cho tất cả.

## Hệ sinh thái Công cụ và Tính năng Nâng cao

Hệ thống cung cấp danh mục tài liệu *Tools & Toolsets* bao gồm hơn 40 công cụ cùng hệ thống tập hợp công cụ (toolset system) linh hoạt. Thông qua MCP Integration, người dùng có thể kết nối bất kỳ máy chủ [[RAG-MCP|MCP]] nào để mở rộng năng lực của tác nhân. Một ví dụ tiêu biểu là dự án `computer-use-linux`, một máy chủ MCP điều khiển máy tính để bàn Linux hỗ trợ đầu vào Wayland và X11.

Bên cạnh đó, hệ thống hỗ trợ tính năng Lên lịch Cron (Cron Scheduling) cho phép thực thi các tác vụ theo lịch trình và gửi kết quả trực tiếp qua nền tảng nhắn tin. Các Tệp Ngữ cảnh (Context Files) giúp định hình mọi cuộc trò chuyện dựa trên ngữ cảnh của từng dự án cụ thể. Đặc biệt, cầu nối cộng đồng `HermesClaw` cho phép chạy đồng thời Hermes Agent và [[OpenClaw Migration|OpenClaw]] trên cùng một tài khoản WeChat.

## Liên quan
- [[OpenHermes-2.5 Benchmark and Mathematical Word Problems]]
- [[OpenHermes-2.5 Benchmark and Mathematical Word Problems]]
- [[AI Agent]]