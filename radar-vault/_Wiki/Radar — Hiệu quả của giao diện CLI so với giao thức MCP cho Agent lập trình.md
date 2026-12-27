---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- CLI
- MCP
- Coding Agents
- Agent Harness
- Model Context Protocol
- Token Cost
updated: '2026-12-27'
status: draft
source_count: 1
---

# Hiệu quả của giao diện CLI so với giao thức MCP cho Agent lập trình

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Báo cáo kinh nghiệm thực tế về việc cung cấp giao diện cho agent: Giao diện dòng lệnh (CLI) hay máy chủ MCP (Model Context Protocol).
- Khẳng định thông tin mô tả về giao diện cấp cho agent có ảnh hưởng tới chi phí cao hơn bản thân giao thức kết nối.
- Agent tự học CLI qua lệnh trợ giúp `--help` tốn chi phí gấp 1.6 đến 2 lần so với việc dùng máy chủ MCP được chuẩn hóa.
- Khi được cung cấp tài liệu tóm tắt CLI 1 trang, chi phí dùng CLI tương đương với MCP trên các chuỗi tác vụ phụ thuộc.
- Quy trình phát triển "ưu tiên CLI" (CLI-first) giúp phát hiện các lỗi bảo mật ẩn mà giao diện web bỏ qua.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hiệu quả của giao diện CLI so với giao thức MCP cho Agent lập trình (chi tiết)|Hiệu quả của giao diện CLI so với giao thức MCP cho Agent lập trình — chi tiết]]

## Nguồn (1)
- [[2026-12-26_radar_CLI-First_Development_for_AI_A|CLI-First Development for AI Agents: An Experience Report Comparing CLI and MCP]] · [link](https://arxiv.org/abs/2612.25155) · 📅 Fri, 25 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Đánh giá tác động của giao diện đến hiệu năng của Computer-Use Agent (chi tiết)]]
- [[Radar — Hiệu quả sử dụng lệnh Bash đơn lẻ đối với Agent lập trình (chi tiết)]]