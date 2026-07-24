---
source_count: 1
sources:
- '[[2026-06-21_httpsrawgithubusercontentcomnousresearch|2026-06-21 httpsrawgithubusercontentcomnousresearch]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Hermes Agent Commands

- **Type:** Command Reference
- **Summary:** Danh sách các lệnh điều khiển và cấu hình cho [[Hermes Agent]] trên các giao diện tương tác.
- **Aliases:** Lệnh [[Hermes Agent]], [[AI Hermes (Nous Research)|Hermes]] CLI Commands

Hệ thống lệnh của [[Hermes Agent]] được thiết kế để nhất quán giữa giao diện dòng lệnh (CLI) và các nền tảng nhắn tin. Để bắt đầu sử dụng cổng tin nhắn, người dùng thực hiện chuỗi lệnh `hermes gateway setup` và `hermes gateway start`. Trong quá trình vận hành, lệnh `hermes portal info` rất hữu ích để kiểm tra cấu hình Tool Gateway.

Trong một phiên hội thoại, các lệnh bắt đầu bằng dấu gạch chéo (`/`) cho phép điều khiển linh hoạt:
- **Quản lý hội thoại:** `/new` hoặc `/reset` để làm mới; `/retry` hoặc `/undo` để thử lại hoặc hoàn tác lượt chat cuối.
- **Cấu hình Agent:** `/model [provider:model]` để đổi mô hình ngôn ngữ; `/personality [name]` để thay đổi tính cách của agent.
- **Tra cứu & Giám sát:** `/skills` (hoặc chỉ gõ `/ `) để xem các kỹ năng khả dụng; `/insights [--days N]` để xem thống kê sử dụng hoặc ngữ cảnh trong N ngày qua.
- **Trạng thái hệ thống:** Các lệnh `/platforms`, `/status`, hoặc `/sethome` giúp kiểm tra trạng thái cụ thể trên từng nền tảng.
- **Ngắt tác vụ:** Trên các nền tảng nhắn tin, lệnh `/stop` hoặc việc gửi một tin nhắn mới sẽ ngay lập tức ngắt công việc hiện tại của agent.

## Liên quan
- [[Cài đặt và Triển khai Hermes Agent]]
- [[OpenHermes (Dataset)]]
- [[AI Hermes (Nous Research)]]
- [[Hermes 3 (LLM)]]
- [[OpenClaw Migration]]