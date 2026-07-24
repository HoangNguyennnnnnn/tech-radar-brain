---
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_affaan-mECC_The_agent_harness_p|2026-06-20 GitHub - affaan-mECC
  The agent harness p]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# ECC (Agent Harness Performance Optimization System)

ECC (Agent Harness Performance Optimization System) là hệ thống tối ưu hóa hiệu năng cho các môi trường chạy [[AI Agent]] (harness-native operator system), được phát triển bởi affaan-m trên GitHub (với hơn 219k sao). Hệ thống này cung cấp một nền tảng toàn diện gồm kỹ năng (skills), bản năng (instincts), tối ưu hóa bộ nhớ, học tập liên tục, quét bảo mật và phát triển hướng nghiên cứu (research-first development).

ECC hoạt động đa nền tảng, tương thích với nhiều harness khác nhau như Codex, Claude Code, Cursor, OpenCode, Gemini, Zed và GitHub Copilot.

## Các tính năng và thành phần cốt lõi
- **Tối ưu hóa Token:** Lựa chọn mô hình, tinh gọn system prompt và quản lý các tiến trình nền.
- **Duy trì Bộ nhớ (Memory Persistence):** Sử dụng các hooks tự động lưu và tải ngữ cảnh xuyên suốt các phiên làm việc.
- **Học tập liên tục (Continuous Learning):** Tự động trích xuất các pattern từ các phiên làm việc thành các kỹ năng tái sử dụng được (như cơ chế trong [[Long-Term Memory (AI)]]).
- **Vòng lặp xác thực (Verification Loops):** Kiểm tra giữa các checkpoint và đánh giá liên tục, đánh giá loại [[LLM-as-Judge Evaluation]] và các chỉ số pass@k.
- **Song song hóa (Parallelization):** Quản lý Git worktrees, phương pháp cascade và mở rộng quy mô thực thi.

## Các phiên bản chính
- **v2.0.0 (Tháng 6/2026):** Đánh dấu sự ổn định của dòng v2 với 261 kỹ năng, lớp nền control-plane (session adapters và MCP inventory), dịch vụ quản lý vòng đời worktree, dòng orchestrator `orch-*` và cộng đồng ECC Discord.
- **v1.9.0:** Giới thiệu kiến trúc cài đặt chọn lọc (selective install) dựa trên manifest và mở rộng hỗ trợ ngôn ngữ lập trình.

Xem thêm các hướng dẫn chi tiết tại [[Hướng dẫn — Sử dụng hằng ngày]], [[AI Agent]] và [[LLM Agents & Frameworks]].