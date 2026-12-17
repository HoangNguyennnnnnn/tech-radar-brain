---
source_count: 12
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-17
---

# Mô hình Vision-Language-Action và chiến lược thao tác robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Vision-Language-Action và chiến lược thao tác robot]] · 12 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Tăng tốc độ suy luận và tối ưu hóa sự phối hợp giữa mô hình ngôn ngữ - thị giác - hành động (VLA) với phần cứng robot là trọng tâm của chuỗi nghiên cứu mới. Khung hệ thống [[Radar — Mô hình Vision-Language-Action và chiến lược thao tác robot|Realtime-VLA TURBO]] đã giải bài toán "suy luận nhanh nhưng robot chạy chậm" bằng cách ổn định hình ảnh đầu vào, căn chỉnh nhịp độ chuyển động và điều khiển phản hồi lực, giúp tay máy nhặt đồ đạt tốc độ nhanh gấp 2,67 lần thao tác biểu diễn của con người. Nghiên cứu DAWN loại bỏ chi phí chạy các mô hình sinh video đắt đỏ lúc thực thi bằng cách chỉ dùng World Model ở pha huấn luyện, đưa độ trễ từ 148,5 ms xuống 79,6 ms trên GPU RTX 4090.

Ở khía cạnh tinh chỉnh lệnh và tính ổn định: Lumo-2-PT giới thiệu phương pháp hậu huấn luyện (post-training) dựa trên thuật toán Bandit để phân bổ tỷ lệ học 15 loại hành động, cho phép robot thực hiện chính xác các câu lệnh chi tiết (vd: "dùng tay kẹp bên trái đặt lon nước vào ngăn giữa"). Mô hình INVAR tách biệt tính bất biến thị giác giúp robot kẹp gắp thực hiện zero-shot từ môi trường giả lập ra thực tế thành công tới 65% (so với 32% của các phương pháp Domain Randomization cũ). Khung ReScope-H hỗ trợ đội robot hợp tác khắc phục lỗi cục bộ (như cửa khép một phần hay hành lang bị chặn) thông qua việc phân tích đồ thị phụ thuộc kế hoạch thay vì phải lập lại kế hoạch toàn bộ từ đầu.

---

## Nguồn (12)
- [[2026-12-17_radar_Worlds_Teach_Actions_Execute_D|Worlds Teach, Actions Execute: Decoupled World-to-Action Distillation for Robot Manipulation]] · [link](https://arxiv.org/abs/2612.23828) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_What_Should_a_Planner_Tell_an_|What Should a Planner Tell an Action Model? An Empirical Study of Context Conditioning in Vision-Language-Action Models]] · [link](https://arxiv.org/abs/2612.23105) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_UViP_Learning_Action-Aligned_S|UViP: Learning Action-Aligned Sensor Utility for Adaptive Visuotactile Manipulation]] · [link](https://arxiv.org/abs/2612.23979) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_SceneFields_Fast_Scene_Represe|SceneFields: Fast Scene Representation for Robotic Manipulation]] · [link](https://arxiv.org/abs/2612.23382) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_RoboWorld4D_A_Coherent_4D_Worl|RoboWorld4D: A Coherent 4D World Model Toward Real-Time Scene Forecasting for Robotic Manipulation]] · [link](https://arxiv.org/abs/2612.23210) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Realtime-VLA_TURBO_Unlocking_F|Realtime-VLA TURBO: Unlocking Faster-than-Demonstration Execution Without Retraining]] · [link](https://arxiv.org/abs/2612.24127) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_ReScope-H_Breakpoint-Driven_Mi|ReScope-H: Breakpoint-Driven Minimal-Disruption Plan Repair for Heterogeneous Multi-Robot Collaboration]] · [link](https://arxiv.org/abs/2612.23704) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_R2DL_Feedforward_Motion_Compen|R2DL: Feedforward Motion Compensation for Tendon-Driven Continuum Manipulators under Load Using RL-Guided Calibration]] · [link](https://arxiv.org/abs/2612.23736) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Lumo-2-PT_Post-Training_Lumo-2|Lumo-2-PT: Post-Training Lumo-2 for Fine-Grained Language Control]] · [link](https://arxiv.org/abs/2612.23741) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Knowing_How_Far_Is_Not_Knowing|Knowing How Far Is Not Knowing Which Way: Robotics Progress Ranking Model for Test-Time Steering]] · [link](https://arxiv.org/abs/2612.23627) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_INVAR_Randomization-Invariant_|INVAR: Randomization-Invariant Visual Representations for Zero-Shot Sim-to-Real]] · [link](https://arxiv.org/abs/2612.23888) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Strike_and_Release_Proximity-G|Strike and Release: Proximity-Guided Transient-Contact Control for Robotic Percussion]] · [link](https://arxiv.org/abs/2612.24042) · 📅 Wed, 16 Dec 2026 00:00:00 -0500