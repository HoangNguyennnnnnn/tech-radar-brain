---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-29
status: draft
source_count: 5
---

# Tương tác Phối hợp Người và Robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tương tác Phối hợp Người và Robot]] · 5 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Các nghiên cứu nâng cao khả năng phối hợp thời gian thực giữa robot và con người. Mô hình Gesture-in-the-Loop (GiL) giúp chính sách Vision-Language-Action (VLA) điều chỉnh và chuyển đổi hành động liên tục thông qua cử chỉ người dùng mà không cần bộ phân loại cử chỉ riêng biệt. Benchmark CollaParte cho thấy hạn chế của các policy VLA hiện tại: chúng học thuộc nhịp độ thời gian của dữ liệu huấn luyện thay vì phản ứng với đối tác; phương pháp Fermata được đề xuất giúp loại bỏ hiện tượng rò rỉ hành động (action leakage) trong action chunking. Nền tảng Alpaca giải quyết bài toán kiểm thử robot di chuyển xã hội với chân đế dual-Ackermann tốc độ 2.0 m/s và cảm biến tích hợp. Để quản lý đa robot, hệ thống SAEC cho phép người vận hành thiết lập danh mục sự kiện động bằng giọng nói/văn bản. Cuối cùng, SHINE sử dụng bộ nhớ cảnh quay theo thời gian kết hợp mô hình $\pi_{0.5}$ để xử lý các chuyển đổi tác vụ không cần reset lại môi trường.

## Nguồn (5)
- [[2026-12-15_radar_Gesture-in-the-Loop_Continuous|Gesture-in-the-Loop: Continuous and Compositional Human-Robot Interaction with Vision-Language-Action Policies]] · [link](https://arxiv.org/abs/2612.17870) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Benchmarking_and_Improving_Rob|Benchmarking and Improving Robot Policies under Timing Shifts of Uncontrolled Partners]] · [link](https://arxiv.org/abs/2612.17541) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Alpaca_An_Interactive_Platform|Alpaca: An Interactive Platform for Social Robot Navigation]] · [link](https://arxiv.org/abs/2612.17737) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Adaptive_Event_Detection_and_C|Adaptive Event Detection and Communication for Multi-Robot Supervision]] · [link](https://arxiv.org/abs/2612.17858) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-29_radar_Speak_Plan_Switch_A_Benchmark_|Speak, Plan, Switch: A Benchmark and Interactive Agent Harness for Acting on Evolving User Intent]] · [link](https://arxiv.org/abs/2612.37610) · 📅 2026-12-28T00:00:00.000Z
