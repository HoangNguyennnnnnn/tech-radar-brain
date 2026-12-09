---
type: note
aliases:
- robot học
- VLA
- world model
- đồng thiết kế
- thao tác phối hợp
- diffusion policy
- CHORD
- UAV hạ cánh
- CoLSI
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-09'
---

# Robot học — world model phản thực tế, tự cải thiện VLA, đồng thiết kế robot

> 🔬 Nghiên cứu · 10 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Đánh giá có thể đánh lừa: bộ kiểm thành công viết tay trong benchmark thao tác mô phỏng có thể chấm 'đạt' cho cách làm sai hoặc chấm trượt cách làm đúng [[2026-11-21_radar_Phantom_Success_Silent_Failure|nguồn]]; giám khảo nằm trong cùng vòng tự cải thiện thì bằng chứng không độc lập với chính sách (SealedLoop) [[2026-11-28_radar_Keep_or_Roll_Back_Out-of-Loop_|nguồn]].
- [[Radar — World model — video dài hạn, 3D thời gian thực, lập kế hoạch, xã hội ảo|World model]] cho quyết định: so kết quả các hành động trong cùng tình huống (WhatIf) [[2026-11-28_radar_WhatIf_Counterfactual_World_Mo|nguồn]]; dự đoán cả hành động đồng đội và tương lai vật lý chung (MAWAM) [[2026-11-21_radar_MAWAM_A_Multi-Agent_World-Acti|nguồn]].
- Coding agent đồng thiết kế phần cứng và chương trình robot, chế tạo thật và phản hồi bằng video (RoboBuilder) [[2026-11-21_radar_RoboBuilder_Agentic_Robot_Co-D|nguồn]].
- Điều khiển: robot chân điều hướng ngoài thực địa nối VLM với điều khiển học được (ROAM) [[2026-11-21_radar_Bridging_vision-language_reaso|nguồn]]; điều khiển toàn thân bằng hàng trăm cơ nhanh hơn (SuperMimic) [[2026-11-27_radar_Fast_Muscle-Driven_Whole-Body_|nguồn]]; bộ nhớ thị giác cho nhiệm vụ phụ thuộc quá khứ (MemJev) [[2026-12-01_radar_MemJev_Training_Jev_for_Hierar|nguồn]].
- Huấn luyện diffusion policy tiết kiệm mẫu bằng tái dùng chuỗi khử nhiễu (CHORD) [[2026-12-03_radar_CHORD_Rollout-Free_Off-Policy_|nguồn]]; benchmark UAV hạ cánh phối hợp trên mặt nghiêng (CoLSI) [[2026-12-03_radar_CoLSI_A_benchmark_for_cooperat|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Robot học — world model phản thực tế, tự cải thiện VLA, đồng thiết kế robot (chi tiết)|Robot học — world model phản thực tế, tự cải thiện VLA, đồng thiết kế robot — chi tiết]]

## Nguồn (10)
- [[2026-12-03_radar_CHORD_Rollout-Free_Off-Policy_|CHORD: Rollout-Free Off-Policy Replay of the Denoising Chain for Sample-Efficient Diffusion-Policy Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.02746) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_CoLSI_A_benchmark_for_cooperat|CoLSI: A benchmark for cooperative UAV landing perception and surface tilt estimation]] · [link](https://arxiv.org/abs/2612.02653) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_MemJev_Training_Jev_for_Hierar|MemJev: Training Jev for Hierarchical Action Policy with Recurrent Visual Memory]] · [link](https://arxiv.org/abs/2611.35688) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_WhatIf_Counterfactual_World_Mo|WhatIf: Counterfactual World Models over Action-Grounded Causal Graphs for Robotic Manipulation]] · [link](https://arxiv.org/abs/2611.33745) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Keep_or_Roll_Back_Out-of-Loop_|Keep or Roll Back? Out-of-Loop Judges for Self-Improving VLA and End-to-End Embodied Policies]] · [link](https://arxiv.org/abs/2611.33794) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Fast_Muscle-Driven_Whole-Body_|Fast Muscle-Driven Whole-Body Motion Tracking with a Differentiable World Model]] · [link](https://arxiv.org/abs/2611.33460) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_RoboBuilder_Agentic_Robot_Co-D|RoboBuilder: Agentic Robot Co-Design with Real-world Video Feedback in the Loop]] · [link](https://arxiv.org/abs/2611.23855) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Phantom_Success_Silent_Failure|Phantom Success, Silent Failure: Auditing the Success Checkers of Simulated Manipulation Benchmarks]] · [link](https://arxiv.org/abs/2611.25179) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_MAWAM_A_Multi-Agent_World-Acti|MAWAM: A Multi-Agent World-Action Model for Coordinated Manipulation]] · [link](https://arxiv.org/abs/2611.25105) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Bridging_vision-language_reaso|Bridging vision-language reasoning and learned control for legged navigation in the wild]] · [link](https://arxiv.org/abs/2611.25215) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung thế giới và mô hình hành động thế giới trong robot]]
- [[Radar — Robot, AI Thể hóa & Bộ nhớ Mô hình Thế giới]]