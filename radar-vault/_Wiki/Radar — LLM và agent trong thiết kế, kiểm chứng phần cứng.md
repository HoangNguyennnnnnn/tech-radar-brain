---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- RTL
- kiểm chứng thiết kế
- UVM
- layout RF
- formal verification
updated: '2026-12-17'
status: draft
source_count: 5
---

# LLM và agent trong thiết kế, kiểm chứng phần cứng

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- Kiểm chứng thiết kế (DV) là nút thắt lớn: DVBench đo agent UVM end-to-end [[2026-11-21_radar_DVBench_End-to-End_Benchmark_f|nguồn]]; agent xây helper assertion đưa chứng minh RTL từ có giới hạn sang không giới hạn [[2026-12-01_radar_From_Bounded_to_Unbounded_RTL_|nguồn]].
- Hiểu đặc tả trước khi viết code: SpecRead tách lỗi đọc sai đặc tả khỏi lỗi viết RTL [[2026-11-27_radar_SpecRead_A_Benchmark_for_Measu|nguồn]]; REFORGE sửa lỗi RTL kèm phản hồi kiểm chứng — qua testbench chưa chứng minh đã hết lỗi [[2026-11-27_radar_REFORGE_LLM-Assisted_RTL_Bug_R|nguồn]].
- RFBench nối ý đồ thiết kế, hình học layout và hành vi điện từ cho RF thụ động [[2026-11-21_radar_RFBench_A_Simulator-Grounded_M|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — LLM và agent trong thiết kế, kiểm chứng phần cứng (chi tiết)|LLM và agent trong thiết kế, kiểm chứng phần cứng — chi tiết]]

## Nguồn (5)
- [[2026-12-01_radar_From_Bounded_to_Unbounded_RTL_|From Bounded to Unbounded RTL Proofs via Agentic Construction of Helper Assertions]] · [link](https://arxiv.org/abs/2611.35233) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_SpecRead_A_Benchmark_for_Measu|SpecRead: A Benchmark for Measuring Whether Language Models Understand Hardware Specifications]] · [link](https://arxiv.org/abs/2609.33699) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_REFORGE_LLM-Assisted_RTL_Bug_R|REFORGE: LLM-Assisted RTL Bug Repair with Structured Context and Verification Feedback]] · [link](https://arxiv.org/abs/2611.33748) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_RFBench_A_Simulator-Grounded_M|RFBench: A Simulator-Grounded Multimodal Benchmark for Passive RF Layout Design and Understanding]] · [link](https://arxiv.org/abs/2611.23410) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_DVBench_End-to-End_Benchmark_f|DVBench: End-to-End Benchmark for Real-World UVM Design Verification Agents]] · [link](https://arxiv.org/abs/2611.25066) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — AI Agent trong Suy luận Cấu trúc, Mã nguồn và Tối ưu hóa Thuật toán]]