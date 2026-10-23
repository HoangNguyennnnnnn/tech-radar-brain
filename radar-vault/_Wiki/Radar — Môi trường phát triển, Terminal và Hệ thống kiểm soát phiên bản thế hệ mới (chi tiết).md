---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-08-23
---

# Môi trường phát triển, Terminal và Hệ thống kiểm soát phiên bản thế hệ mới — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Môi trường phát triển, Terminal và Hệ thống kiểm soát phiên bản thế hệ mới]] · 5 nguồn · 🗓 2026-08-23

## Tổng hợp đầy đủ

- **Trình soạn thảo và Terminal thế hệ mới**:
  - `Zed` (26) là trình soạn thảo mã nguồn multiplayer, hiệu năng cao được viết bằng Rust, tối ưu hóa tốc độ phản hồi và hỗ trợ nhiều người cùng viết mã chung.
  - `Warp` (54) định nghĩa lại terminal thành một môi trường phát triển agentic. Warp tích hợp sẵn coding agent (được tài trợ bởi OpenAI và chạy bằng các mô hình GPT) hoặc cho phép người dùng tự mang theo CLI agent riêng (Claude Code, Gemini CLI). Dự án cũng giới thiệu chương trình "Oz for OSS" hỗ trợ các dự án mã nguồn mở tự động hóa việc phân loại issue và review PR.
  - `Zellij` (25) là một terminal workspace (bộ chia màn hình terminal - multiplexer) viết bằng Rust, hướng tới sự đơn giản nhưng mạnh mẽ, hỗ trợ cộng tác multiplayer và hệ thống plugin biên dịch sang WebAssembly.
  - `Starship` (8) cung cấp prompt tối giản, cực nhanh và có khả năng tùy biến vô hạn cho bất kỳ shell nào, hỗ trợ hiển thị thông tin ngữ cảnh thông minh.
- **Kiểm soát phiên bản**:
  - `Jujutsu (jj)` (39) là hệ thống quản lý phiên bản tách biệt giao diện người dùng và thuật toán khỏi hệ thống lưu trữ vật lý. Hiện tại, Jujutsu sử dụng kho lưu trữ Git làm lớp lưu trữ, giúp nó tương thích trực tiếp với các công cụ Git hiện có nhưng quản lý bookmark và siêu dữ liệu ở lớp riêng bên ngoài.

## Nguồn (5)
- [[2026-08-23_radar_starshipstarship|starship/starship]] · [link](https://github.com/starship/starship)
- [[2026-08-22_radar_zellij-orgzellij|zellij-org/zellij]] · [link](https://github.com/zellij-org/zellij)
- [[2026-08-22_radar_zed-industrieszed|zed-industries/zed]] · [link](https://github.com/zed-industries/zed)
- [[2026-08-22_radar_jj-vcsjj|jj-vcs/jj]] · [link](https://github.com/jj-vcs/jj)
- [[2026-08-21_radar_warpdotdevwarp|warpdotdev/warp]] · [link](https://github.com/warpdotdev/warp)