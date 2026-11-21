---
source_count: 11
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-09-16
---

# Hệ sinh thái và Khung phát triển AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái và Khung phát triển AI Agent]] · 11 nguồn · 🗓 2026-09-16

## Tổng hợp đầy đủ

- **Sự phát triển của các nền tảng quản lý Agent**: [[Radar — Hệ sinh thái và Khung phát triển AI Agent|LibreChat]] cập nhật phiên bản v0.8.8-rc3 bổ sung API quản lý Agent (beta), cho phép tạo, khám phá, cập nhật và xóa Agent cũng như quản lý tệp tin và kỹ năng của chúng. Tính năng "attached workspaces" (thử nghiệm) cho phép Agent thực thi lệnh Bash, duyệt thư mục, tìm kiếm tệp và chỉnh sửa mã nguồn với quyền kiểm soát chặt chẽ từ quản trị viên (chế độ Ask, Allow, Deny cho việc ghi tệp và chạy lệnh).
- **Tích hợp API và Môi trường thực thi**: Nango giải quyết bài toán kết nối khi cung cấp nền tảng mã nguồn mở giúp [[AI Agent]] tương tác với hơn 1.000 API, tự động xử lý xác thực OAuth, lưu trữ token và quản lý lưu lượng. ZeroClaw là một runtime viết bằng Rust, chạy độc lập trên máy cá nhân, kết nối với hơn 20 nhà cung cấp LLM và hỗ trợ hơn 30 kênh giao tiếp (Discord, Telegram, Matrix, Email, Webhooks...).
- **Quản lý Agent song song và Giao diện chuyên dụng**: Orca (AI Orchestrator) cho phép các nhà phát triển chạy song song nhiều agent như Codex, ClaudeCode, OpenCode trên các nhánh git (worktree) cô lập để so sánh kết quả và hợp nhất mã nguồn tối ưu nhất. Agent-Native là khung phát triển TypeScript giúp đồng bộ hóa trạng thái ứng dụng và dữ liệu giữa Agent và giao diện người dùng mà không cần Agent phải "click" qua UI. DeskcommCRM ứng dụng mô hình này vào hệ thống quản lý bán hàng qua WhatsApp (WAHA), tự động hóa quy trình tư vấn và phân loại khách hàng ngay trên máy chủ tự lưu trữ.
- **Bảo mật thực thi với MicroVM**: Microsandbox cung cấp thư viện và runtime chạy các tác vụ của [[AI Agent]] bên trong các máy ảo siêu nhỏ (microVM) cô lập ở cấp độ phần cứng, tương thích với OCI (Docker Hub, GHCR) và có thời gian khởi động trung bình dưới 100ms, giúp bảo vệ hệ thống chủ khỏi các đoạn mã không đáng tin cậy do Agent thực thi.

## Nguồn (11)
- [[2026-09-16_radar_Pasta-DevsMarinara-Engine|Pasta-Devs/Marinara-Engine]] · [link](https://github.com/Pasta-Devs/Marinara-Engine)
- [[2026-09-16_radar_danny-avilaLibreChat|danny-avila/LibreChat]] · [link](https://github.com/danny-avila/LibreChat)
- [[2026-09-16_radar_NangoHQnango|NangoHQ/nango]] · [link](https://github.com/NangoHQ/nango)
- [[2026-09-16_radar_rlaopeoh-my-hermes|rlaope/oh-my-hermes]] · [link](https://github.com/rlaope/oh-my-hermes)
- [[2026-09-15_radar_zeroclaw-labszeroclaw|zeroclaw-labs/zeroclaw]] · [link](https://github.com/zeroclaw-labs/zeroclaw)
- [[2026-09-15_radar_ever-coever-gauzy|ever-co/ever-gauzy]] · [link](https://github.com/ever-co/ever-gauzy)
- [[2026-09-15_radar_ColeMurraybackground-agents|ColeMurray/background-agents]] · [link](https://github.com/ColeMurray/background-agents)
- [[2026-09-14_radar_stablyaiorca|stablyai/orca]] · [link](https://github.com/stablyai/orca)
- [[2026-09-14_radar_BuilderIOagent-native|BuilderIO/agent-native]] · [link](https://github.com/BuilderIO/agent-native)
- [[2026-09-13_radar_melgarafaelDeskcommCRM|melgarafael/DeskcommCRM]] · [link](https://github.com/melgarafael/DeskcommCRM)
- [[2026-09-13_radar_superradcompanymicrosandbox|superradcompany/microsandbox]] · [link](https://github.com/superradcompany/microsandbox)