---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Multi-Agent Systems
- Silent Failures
- Agentic Frameworks
- Software Bugs
- Orchestration
updated: '2026-12-27'
status: draft
source_count: 1
---

# Lỗi ẩn và điểm yếu kiến trúc trong các hệ thống Multi-Agent

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Vấn đề

- Lỗi trong hệ thống Multi-Agent chủ yếu xuất hiện âm thầm (silent failures), không phát ra thông báo lỗi (error exception) nhưng làm hỏng kết quả cuối cùng. · 🗓 2026-12-27
- Các lỗi phối hợp như giao tiếp hỏng (faulty handoffs) và mất bối cảnh chia sẻ (lost shared context) rất khó định vị và khắc phục. · 🗓 2026-12-27

## Điểm chính

- Phân tích 303 lỗi đã được sửa trên 6 khung làm việc Multi-Agent phổ biến.
- Nguyên nhân chính: Lỗi logic điều khiển và logic dữ liệu trong mã điều phối (orchestration code).
- Giai đoạn phát sinh lỗi phổ biến nhất: Khi agent chuyển đổi kế hoạch thành cuộc gọi công cụ (tool calls).
- Lỗi ở ranh giới Model-Tool thường phát ra thông báo lỗi rõ ràng; trong khi lỗi ở pipeline đầu ra thường im lặng sụp đổ (silent failure).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lỗi ẩn và điểm yếu kiến trúc trong các hệ thống Multi-Agent (chi tiết)|Lỗi ẩn và điểm yếu kiến trúc trong các hệ thống Multi-Agent — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_An_Anatomy_of_Agent-Specific_B|An Anatomy of Agent-Specific Bugs in LLM-Based Multi-Agent Systems]] · [link](https://arxiv.org/abs/2612.32710) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khảo sát chi phí và hiệu quả của cơ chế đồng thuận trong hệ thống Multi-Agent (chi tiết)]]