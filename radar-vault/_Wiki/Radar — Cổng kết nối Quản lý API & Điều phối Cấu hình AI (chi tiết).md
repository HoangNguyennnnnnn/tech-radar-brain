---
type: note
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-02'
---

# Cổng kết nối Quản lý API & Điều phối Cấu hình AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cổng kết nối Quản lý API & Điều phối Cấu hình AI]] · 2 nguồn · 🗓 2026-11-30

## Tổng hợp đầy đủ

- **OmniRoute**: 
  - Là giải pháp lớp trung gian ([[Radar — Cổng kết nối Quản lý API & Điều phối Cấu hình AI|AI Gateway]]) mã nguồn mở theo giấy phép MIT, giải quyết nhu cầu quản lý API và tối ưu hóa chi phí token, giúp lập trình viên tận dụng tối đa các gói miễn phí từ hàng chục nhà cung cấp.
  - Kết nối tới 375 nhà cung cấp dịch vụ (bao gồm Groq, ModelScope, DeepSeek, Kimi, Claude...) và hơn 1.400 mô hình AI (bao gồm Kimi, Claude, GPT, Gemini, GLM, DeepSeek, MiniMax).
  - Tích hợp hệ thống tự động theo dõi hạn mức (quota), deduplicate nhóm tài khoản, điều hướng yêu cầu API và cơ chế chuyển đổi dự phòng (fallback) khi hết quota.
  - Sử dụng thuật toán/kỹ thuật nén dữ liệu prompt đầu vào RTK + Caveman giúp giảm đáng kể lượng token tiêu thụ và chi phí, giữ nguyên ngữ cảnh làm việc và tránh đứt đoạn khi đang lập trình với các CLI Agent.

- **CC-Switch CLI**: 
  - Công cụ đơn giản hóa việc quản lý cấu hình các CLI lập trình trên máy cá nhân thông qua giao diện TUI/CLI.
  - Cho phép chuyển đổi nhanh chóng giữa các nhà cung cấp dịch vụ API và [[Radar — Công cụ lập trình AI & Đại lý tự động (AI Coding & Agents)|công cụ lập trình AI]] bao gồm: Claude Code, Codex, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]] CLI, OpenCode, Hermes, OpenClaw.
  - Tương thích hoàn toàn với tính năng đồng bộ WebDAV, hỗ trợ giữ nguyên cấu hình làm việc đồng nhất trên nhiều thiết bị khác nhau.

## Nguồn (2)
- [[2026-11-04_radar_cheaper-inferenceOmniRoute|cheaper-inference/OmniRoute]] · [link](https://github.com/cheaper-inference/OmniRoute)
- [[2026-11-21_radar_SaladDaycc-switch-cli|SaladDay/cc-switch-cli]] · [link](https://github.com/SaladDay/cc-switch-cli)

## Liên quan
- [[Radar — Công cụ hỗ trợ Lập trình, Trình biên dịch và Gateway AI]]