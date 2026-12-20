---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-20
status: draft
source_count: 27
---

# Mô hình Vision-Language-Action và chiến lược thao tác robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Vision-Language-Action và chiến lược thao tác robot]] · 27 nguồn · 🗓 2026-12-20

## Tổng hợp đầy đủ

# KẾT QUẢ:

- **Xu hướng phát triển và Lập luận - Hành động của VLA:**
  - Trọng tâm nghiên cứu AI đang chuyển từ việc chỉ "nhìn và hiểu" sang "lập luận và hành động". Các mô hình Vision-Language-Action (VLA) đang được cải tiến để xử lý tác vụ dài hạn (long-horizon) thông qua kết hợp lập kế hoạch phân cấp và thực thi dựa trên ngôn ngữ.
  - Đang xuất hiện xu hướng nổi bật là dùng các mô hình ngôn ngữ để "lập trình" hoặc "hướng dẫn" robot, thay vì phải huấn luyện lại từ đầu.

- **Tối ưu tốc độ suy luận, giảm độ trễ và phối hợp phần cứng:**
  - Khung hệ thống [[Radar — Mô hình Vision-Language-Action và chiến lược thao tác robot|Realtime-VLA TURBO]] giải bài toán "suy luận nhanh nhưng robot chạy chậm" bằng cách ổn định hình ảnh đầu vào, căn chỉnh nhịp độ chuyển động và điều khiển phản hồi lực, giúp tay máy nhặt đồ đạt tốc độ nhanh gấp 2,67 lần thao tác biểu diễn của con người.
  - Nghiên cứu DAWN loại bỏ chi phí chạy các mô hình sinh video đắt đỏ lúc thực thi bằng cách chỉ dùng World Model ở pha huấn luyện, đưa độ trễ từ 148,5 ms xuống 79,6 ms trên GPU RTX 4090.
  - Nhằm vượt qua rào cản lớn về độ trễ suy luận và tính an toàn trong thực tế, các nghiên cứu mới tập trung vào việc nén bộ nhớ KV (Key-Value) và tối ưu hóa chính sách truy vấn để giúp mô hình hoạt động hiệu quả trên các thiết bị có tài nguyên hạn chế.

- **Tinh chỉnh lệnh, tính ổn định và Sim-to-Real:**
  - Lumo-2-PT giới thiệu phương pháp hậu huấn luyện (post-training) dựa trên thuật toán Bandit để phân bổ tỷ lệ học 15 loại hành động, cho phép robot thực hiện chính xác các câu lệnh chi tiết (vd: "dùng tay kẹp bên trái đặt lon nước vào ngăn giữa").
  - Mô hình INVAR tách biệt tính bất biến thị giác giúp robot kẹp gắp thực hiện zero-shot từ môi trường giả lập ra thực tế thành công tới 65% (so với 32% của các phương pháp Domain Randomization cũ).

- **Hợp tác đa robot và khắc phục lỗi:**
  - Khung ReScope-H hỗ trợ đội robot hợp tác khắc phục lỗi cục bộ (như cửa khép một phần hay hành lang bị chặn) thông qua việc phân tích đồ thị phụ thuộc kế hoạch thay vì phải lập lại kế hoạch toàn bộ từ đầu.

## Nguồn (27)
- [[2026-12-19_radar_COOK-E_Beyond_Solo_Tasks_Towar|COOK-E: Beyond Solo Tasks, Towards Human-Robot Collaboration in Long-Horizon Kitchen Tasks]] · [link](https://arxiv.org/abs/2612.27404) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Forging_Obstacles_into_Reasoni|Forging Obstacles into Reasoning via Guided Exploration]] · [link](https://arxiv.org/abs/2612.27975) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_CoWM_Budget-Adaptive_Latent_Pl|CoWM: Budget-Adaptive Latent Planning with Action-Coherent World Model]] · [link](https://arxiv.org/abs/2612.28519) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_COBIR_Adaptive_Intervention-Mo|COBIR: Adaptive Intervention-Mode Routing for Cost-Efficient Reasoning]] · [link](https://arxiv.org/abs/2612.28357) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Amortizing_Both_Levels_of_Hier|Amortizing Both Levels of Hierarchical JEPA Planning with Learned Macro-Action Proposals and Action Decoders]] · [link](https://arxiv.org/abs/2612.27272) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Adaptive_Human_Oversight_for_T|Adaptive Human Oversight for Targeting: A Dynamic State Variable Framework]] · [link](https://arxiv.org/abs/2612.27429) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Act_Observe_Evolve_Dynamics-Gr|Act, Observe, Evolve: Dynamics-Grounded Real2Sim2Real for Adaptive Deformable Manipulation]] · [link](https://arxiv.org/abs/2612.28265) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_A_Fusion_of_Minds_Multi-Teache|A Fusion of Minds: Multi-Teacher On-Policy Distillation across Dynamic Depth]] · [link](https://arxiv.org/abs/2612.28238) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_ADAPT-M_Adaptive_Observation-C|ADAPT-M: Adaptive Observation-Conditioned Priors for Multi-Task Robotic Manipulation]] · [link](https://arxiv.org/abs/2612.25728) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Horizon-Adaptive_Residual_Lear|Horizon-Adaptive Residual Learning for Multi-Horizon Phycocyanin Forecasting]] · [link](https://arxiv.org/abs/2612.23418) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Zero-Shot_Document_Image_Quali|Zero-Shot Document Image Quality Assessment from a Vision-Language Model's Internal States]] · [link](https://arxiv.org/abs/2612.27669) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Weight-Space_Programming_of_Re|Weight-Space Programming of Reusable Neural Representations for Human Activity Recognition]] · [link](https://arxiv.org/abs/2612.28354) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_SkipBand_Training_VLMs_on_Ques|SkipBand: Training VLMs on Questions That Are Hard, but Not Too Hard]] · [link](https://arxiv.org/abs/2612.27653) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Ego2Robot_Generating_Object-Ce|Ego2Robot: Generating Object-Centric Robot Demonstrations from Egocentric Videos with Astra]] · [link](https://arxiv.org/abs/2612.28251) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Dependency-guided_Partitioning|Dependency-guided Partitioning and Scheduling for Accelerating Vision-Language-Action Inference]] · [link](https://arxiv.org/abs/2612.28082) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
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
