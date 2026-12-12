---
aliases:
- TMerge
- Multi-agent
- Workspace Forking
- Model Call Reuse
- OSWorld
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-12
---

# Khung thực thi song song TMerge cho AI Agent

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- Ra mắt TMerge, hệ thống hỗ trợ chạy đồng thời nhiều AI Agent hoặc cộng tác người - agent trên cùng không gian làm việc.
- Áp dụng cơ chế tách nhánh (fork) môi trường ảo và tự động gộp (merge) kết quả.
- Tái sử dụng các kết quả gọi mô hình đắt đỏ nếu đầu vào không đổi, chỉ thực thi lại các gọi công cụ (tool call) giá rẻ trên không gian làm việc mới nhất.
- Tăng tốc độ thực thi trung bình 32% so với chạy tuần tự và tới 61% so với các giải pháp hiện hành trên các bộ kiểm thử [[Radar — Agent điều khiển máy tính, web và điện thoại|OSWorld]], WebArena, TerminalBench.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung thực thi song song TMerge cho AI Agent (chi tiết)|Khung thực thi song song TMerge cho AI Agent — chi tiết]]

## Nguồn (1)
- [[2026-12-10_radar_TMerge_Serializable_Execution_|TMerge: Serializable Execution for Concurrent AI Agents at Parallel Speed]] · [link](https://arxiv.org/abs/2612.14219) · 📅 Thu, 10 Dec 2026 00:00:00 -0500