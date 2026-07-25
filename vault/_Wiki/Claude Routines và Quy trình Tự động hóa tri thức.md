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

# Claude Routines và Quy trình Tự động hóa tri thức

- **Type:** Automation / Nightly Routine System
- **Summary:** Cơ chế tự động hóa định kỳ vận hành bởi [[CLAUDE]] và [[Claude Code]] nhằm tổng hợp, đồng bộ hóa nguồn dữ liệu và duy trì sự ổn định của [[Knowledge base|cơ sở tri thức]] LLM Wiki.
- **Aliases:** [[CLAUDE]] Routine, [[Claude Code]] Routines, Nightly [[CLAUDE]] Routine

## Luồng Vận hành Tự động và Nền tảng Đám mây
Để duy trì tính sống động và cấu trúc chặt chẽ của kho tri thức cá nhân theo triết lý [[Nightly Dreaming (LLM Wiki)]], hệ thống vận hành các tiến trình tự động hóa chuyên sâu:
- **Nightly Claude Routine:** Một quy trình định kỳ chạy tự động vào ban đêm, có nhiệm vụ tổng hợp các nguồn dữ liệu vừa được thu thập để cập nhật vào [[Knowledge base|cơ sở tri thức]] vĩnh viễn của người dùng.
- **[[Claude Code]] Routines:** Chạy trực tiếp trên hạ tầng đám mây của Anthropic theo một lịch trình (cadence) cố định, đảm bảo các tác vụ biên dịch và đồng bộ tri thức vẫn diễn ra liên tục ngay cả khi máy tính cá nhân của người dùng đã được đóng lại.

## Cấu hình Môi trường Cục bộ và Cài đặt
Việc thiết lập các thông số kết nối và quản lý không gian làm việc của các trợ lý Claude được phân bổ tại các tệp cấu hình chuyên biệt:
- **Claude Desktop:** Tệp cấu hình tích hợp MCP được lưu trữ tại đường dẫn `claude_desktop_config.json`.
- **Claude Code:** Lưu trữ toàn bộ các thiết lập không gian làm việc và môi trường thực thi tại tệp `.claude/settings.json`.

## Liên quan
- [[Tài liệu Tích hợp Obsidian, CLI và Công cụ AI 2026]]
- [[Schema (LLM Wiki)]]
- [[LLM Wiki và Hệ thống Tri thức Cá nhân]]
- [[Schema CLAUDE]]