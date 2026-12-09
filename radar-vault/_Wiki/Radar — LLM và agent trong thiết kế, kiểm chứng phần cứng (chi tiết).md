---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-03
---

# LLM và agent trong thiết kế, kiểm chứng phần cứng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — LLM và agent trong thiết kế, kiểm chứng phần cứng]] · 5 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

5 bài arXiv về LLM và agent cho thiết kế, kiểm chứng phần cứng.

- Đưa chứng minh [[Radar — LLM và agent trong thiết kế, kiểm chứng phần cứng|RTL]] từ có giới hạn sang không giới hạn nhờ agent xây helper assertion — có thuộc tính đích chạy engine hàng tháng vẫn chưa giải được. [[2026-12-01_radar_From_Bounded_to_Unbounded_RTL_|nguồn]]
- SpecRead: benchmark đo LLM có hiểu đặc tả phần cứng không, tách lỗi đọc sai đặc tả khỏi lỗi viết [[Radar — LLM và agent trong thiết kế, kiểm chứng phần cứng|RTL]]. [[2026-11-27_radar_SpecRead_A_Benchmark_for_Measu|nguồn]]
- REFORGE: sửa lỗi [[Radar — LLM và agent trong thiết kế, kiểm chứng phần cứng|RTL]] có LLM hỗ trợ với ngữ cảnh có cấu trúc và phản hồi kiểm chứng — biên dịch hay qua testbench chưa chứng minh lỗi đã được gỡ. [[2026-11-27_radar_REFORGE_LLM-Assisted_RTL_Bug_R|nguồn]]
- RFBench: benchmark đa phương thức dựa trên mô phỏng cho thiết kế và hiểu [[Radar — LLM và agent trong thiết kế, kiểm chứng phần cứng|layout RF]] thụ động — nối ý đồ thiết kế, hình học layout và hành vi điện từ. [[2026-11-21_radar_RFBench_A_Simulator-Grounded_M|nguồn]]
- DVBench: benchmark end-to-end cho agent [[Radar — LLM và agent trong thiết kế, kiểm chứng phần cứng|kiểm chứng thiết kế]] phần cứng theo [[Radar — LLM và agent trong thiết kế, kiểm chứng phần cứng|UVM]] thực tế — [[Radar — LLM và agent trong thiết kế, kiểm chứng phần cứng|kiểm chứng thiết kế]] (DV) là nút thắt lớn, tốn nhiều công sức. [[2026-11-21_radar_DVBench_End-to-End_Benchmark_f|nguồn]]

## Nguồn (5)
- [[2026-12-01_radar_From_Bounded_to_Unbounded_RTL_|From Bounded to Unbounded RTL Proofs via Agentic Construction of Helper Assertions]] · [link](https://arxiv.org/abs/2611.35233) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_SpecRead_A_Benchmark_for_Measu|SpecRead: A Benchmark for Measuring Whether Language Models Understand Hardware Specifications]] · [link](https://arxiv.org/abs/2609.33699) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_REFORGE_LLM-Assisted_RTL_Bug_R|REFORGE: LLM-Assisted RTL Bug Repair with Structured Context and Verification Feedback]] · [link](https://arxiv.org/abs/2611.33748) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_RFBench_A_Simulator-Grounded_M|RFBench: A Simulator-Grounded Multimodal Benchmark for Passive RF Layout Design and Understanding]] · [link](https://arxiv.org/abs/2611.23410) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_DVBench_End-to-End_Benchmark_f|DVBench: End-to-End Benchmark for Real-World UVM Design Verification Agents]] · [link](https://arxiv.org/abs/2611.25066) · 📅 Fri, 20 Nov 2026 00:00:00 -0500