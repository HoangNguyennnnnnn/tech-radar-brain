---
type: note
aliases:
- TagOut
- TURF
- SHARK
- PandaProbe
- LongMemOS
- EDGAR
- Causal Trust Graph
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
updated: '2027-01-02'
---

# Kiến trúc, Bộ nhớ và Cơ chế Khôi phục Lỗi cho AI Agent

> 📄 Thông tin · 7 nguồn · 🗓 🆕 Mới 2026-12-04

## Điểm chính

- TagOut hỗ trợ giới hạn công cụ của agent ở thời gian chạy mà không gây ra từ chối hái nhầm hoặc hứa hão.
- TURF đánh giá mức độ rủi ro thất bại của agent bằng cách kết hợp sự phân tán đầu ra và bất đồng về ngữ nghĩa.
- SHARK bổ sung đầu đọc chuỗi (sequential head) giúp lập bản đồ kế hoạch công cụ tương thích với mô hình thực thi.
- PandaProbe cho phép agent tự phân tích thất bại và đề xuất chỉnh sửa quy tắc hoạt động qua các phiên.
- LongMemOS cung cấp hệ điều hành bộ nhớ dài hạn bằng Rust với chi phí ghi bằng 0 LLM và 0 nhúng dữ liệu.
- EDGAR sử dụng đồ thị phụ thuộc thực thi và sổ đồ fakta để khôi phục lộ trình khi agent gặp lỗi.
- Causal Claim-to-Trust Graph giúp hiệu chỉnh niềm tin của supervisor đối với các [[Radar — Châm biếm và trò chơi về văn hoá AI trên Show HN|subagent]] dựa trên nguyên nhân gốc rễ của thất bại.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiến trúc, Bộ nhớ và Cơ chế Khôi phục Lỗi cho AI Agent (chi tiết)|Kiến trúc, Bộ nhớ và Cơ chế Khôi phục Lỗi cho AI Agent — chi tiết]]

## Nguồn (7)
- [[2026-12-04_radar_TagOut_Safely_Restricting_Agen|TagOut: Safely Restricting Agent Tools Without Over-Refusal or False Promises]] · [link](https://arxiv.org/abs/2612.04470) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_TURF_Outcome-Grounded_Uncertai|TURF: Outcome-Grounded Uncertainty Quantification for Tool-Interacting LLM Agents]] · [link](https://arxiv.org/abs/2612.04571) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_SHARK_A_Sequential_Head_for_Ag|SHARK: A Sequential Head for Agentic Roadmaps over Evolving ToolKits]] · [link](https://arxiv.org/abs/2612.05225) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_PandaProbe_Agents_That_Learn_f|PandaProbe: Agents That Learn from Mistakes by Revising Their Own Rules]] · [link](https://arxiv.org/abs/2612.05227) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_LongMemOS_Zero-LLM-Write_Deter|LongMemOS: Zero-LLM-Write Deterministic Long-Term Memory for Enterprise AI Agents]] · [link](https://arxiv.org/abs/2612.04831) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_EDGAR_Experience-_and_Graph-Gu|EDGAR: Experience- and Graph-Guided Recovery for Agentic Reasoning]] · [link](https://arxiv.org/abs/2612.05065) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Causal_Claim-to-Trust_Graph_Ca|Causal Claim-to-Trust Graph: Calibrating Long-Horizon Trust from Claim-Level Failure Provenance]] · [link](https://arxiv.org/abs/2612.04824) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Kiến trúc Bộ nhớ và Quản lý Ngữ cảnh cho AI Agent]]