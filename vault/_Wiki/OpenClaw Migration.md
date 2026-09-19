---
source_count: 1
sources:
- '[[2026-06-21_httpsrawgithubusercontentcomnousresearch|2026-06-21 httpsrawgithubusercontentcomnousresearch]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Quy trình và công cụ tự động di chuyển dữ liệu, cấu hình, kỹ năng từ môi trường OpenClaw sang hệ sinh thái Hermes Agent."
aliases: ["openclaw-migration` skill"]
---

# OpenClaw Migration

Cơ chế và lệnh di chuyển tự động dữ liệu, cấu hình, kỹ năng và khóa API từ môi trường OpenClaw sang [[Hermes Agent]].

## Quy trình Phát hiện và Di chuyển Tự động

OpenClaw migration là quá trình chuyển đổi liền mạch các thiết lập, ký ức, kỹ năng và khóa API hiện có từ OpenClaw sang hệ sinh thái của [[Hermes Agent]]. Trình hướng dẫn cài đặt `hermes setup` có khả năng tự động phát hiện thư mục `~/.openclaw` ngay trong lần thiết lập đầu tiên. 

Ngoài ra, kỹ năng chuyên biệt mang tên `openclaw-migration` cung cấp một quy trình di chuyển tương tác được hướng dẫn bởi trợ lý AI, đi kèm với các bản xem trước thử nghiệm (dry-run previews) giúp người dùng kiểm soát chính xác dữ liệu trước khi thực hiện.

## Các Lệnh và Cờ Cấu hình Di chuyển

Quá trình di chuyển được hỗ trợ thông qua tập lệnh dòng lệnh với nhiều tùy chọn cờ khác nhau:

- `hermes claw migrate`: Thực hiện tương tác di chuyển dữ liệu từ OpenClaw.
- `hermes claw migrate --dry-run`: Cung cấp bản xem trước những gì sẽ được di chuyển từ OpenClaw mà không thực hiện thay đổi thực tế.
- `hermes claw migrate --preset user-data`: Di chuyển riêng dữ liệu người dùng mà không bao gồm các thông tin bảo mật (secrets).
- `hermes claw migrate --overwrite`: Giải quyết xung đột dữ liệu bằng cách ghi đè lên dữ liệu hiện có.

Khi tiến hành di chuyển, tệp nhân cách `SOUL.md` sẽ được nhập vào hệ thống. Các kỹ năng do người dùng tạo trước đó từ OpenClaw sẽ được đưa vào thư mục `~/.hermes/skills/openclaw-imports/`. Tiến trình này cũng thực hiện nhập các bí mật được phép truy cập (allowlisted secrets) bao gồm tài khoản cho Telegram, OpenRouter, OpenAI, Anthropic và ElevenLabs. Hơn thế nữa, khi sử dụng cờ `--workspace-target`, các hướng dẫn không gian làm việc từ tệp `AGENTS.md` cũng sẽ được tích hợp đầy đủ.

## Liên quan
- [[AI Hermes (Nous Research)]]
- [[Cài đặt và Triển khai Hermes Agent]]