---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
aliases:
- DAWN
- VLA
- Realtime-VLA TURBO
- Lumo-2-PT
- RoboPRM
- INVAR
- ReScope-H
- SceneFields
- JEPA
- Qwen
updated: '2027-01-01'
status: draft
source_count: 34
---

# Mô hình Vision-Language-Action và chiến lược thao tác robot

> 📈 Xu hướng · 34 nguồn · 🗓 🔄 Cập nhật 2026-12-21

## Điểm chính

- Khai thác không gian biểu diễn thị giác mạnh (DINO-v3, PE-Spatial) làm không gian chính cho VLA giúp đạt 96.95% thành công trên LIBERO mà không cần tiền huấn luyện hành động robot quy mô lớn.
- Khắc phục lỗi "học tắt memorization" vị trí của VLA bằng cách kết hợp từ chỉ hướng tương đối (từ SAM 2/độ sâu) và dữ liệu di chuyển không gắp (18 phút dữ liệu script).
- Phương pháp Reshaping Action Flow giúp điều chỉnh hành vi VLA cục bộ khi gặp chướng ngại vật mới mà không làm mất kỹ năng cũ.
- POGD và Active Perception cấp khả năng chủ động điều chỉnh góc nhìn camera cổ tay/đầu robot để tìm kiếm đối tượng bị che khuất, tăng tỷ lệ thành công tác vụ từ 22.4% lên 56.5%.
- Ego-MINT hợp nhất 11,128 giờ dữ liệu video góc nhìn thứ nhất của người và robot thành từ vựng hành vi chung (coarse-to-fine behavior vocabulary).
- EASE đánh giá mức độ nhạy cảm thi hành (execution sensitivity) để lượng hóa hỗn hợp (mixed-precision quantization) hiệu quả cho mô hình VLA.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình Vision-Language-Action và chiến lược thao tác robot (chi tiết)|Mô hình Vision-Language-Action và chiến lược thao tác robot — chi tiết]]

## Nguồn (34)
- [[2026-12-17_radar_From_Visual_Priors_to_Actions_|From Visual Priors to Actions: Vision-First Language-Conditioned Manipulation]] · [link](https://arxiv.org/abs/2612.24082) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_A_Few_Minutes_of_Robot_Motion_|A Few Minutes of Robot Motion Make Location Words Usable for a VLA]] · [link](https://arxiv.org/abs/2612.23524) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Reshaping_Action_Flow_Behavior|Reshaping Action Flow: Behavior Correction for Flow-Matching Vision-Language-Action Policies]] · [link](https://arxiv.org/abs/2612.19798) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Learning_Where_to_Look_Privile|Learning Where to Look: Privileged Observation-Goal Distillation for Active VLA Manipulation]] · [link](https://arxiv.org/abs/2612.19612) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Ego-MINT_Learning_Generalist_M|Ego-MINT: Learning Generalist Manipulation Policies from Ego-Centric Human and Robot Data]] · [link](https://arxiv.org/abs/2612.19892) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_EASE_Guiding_Vision-Language-A|EASE: Guiding Vision-Language-Action Model Quantization with Execution-Aware Sensitivity]] · [link](https://arxiv.org/abs/2612.19715) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Understanding_Active_Perceptio|Understanding Active Perception in MLLM-Based Robot Policies]] · [link](https://arxiv.org/abs/2612.20083) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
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

## Liên quan
- [[Radar — Điều khiển Robot và Mô phỏng Hành động trong Robot Học]]
- [[Radar — Hạn chế suy luận và tính thiếu gắn kết hành động của mô hình VLA]]
- [[Radar — Học máy đa động lực và lập kế hoạch không gian ẩn trong Robot học sâu]]
- [[Radar — Phương pháp RoLT điều khiển robot bằng văn bản không cần kiến trúc VLA chuyên]]
- [[Radar — Tối ưu hóa và Độ tin cậy cho Robot dựa trên Vision-Language-Action (VLA) (chi tiết)]]
- [[Radar — Bộ thích ứng RayWrist khôi phục góc nhìn cổ tay cho mô hình VLA]]
- [[Radar — Trí tuệ Nhân tạo Tương tác, Robot và Hệ thống Multi-Agent]]