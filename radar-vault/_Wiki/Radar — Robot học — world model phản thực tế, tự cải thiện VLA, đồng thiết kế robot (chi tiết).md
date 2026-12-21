---
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-12-04'
---

# Robot học — world model phản thực tế, tự cải thiện VLA, đồng thiết kế robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Robot học — world model phản thực tế, tự cải thiện VLA, đồng thiết kế robot]] · 10 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

8 bài arXiv về robot học.

- MemJev: chính sách hành động phân cấp với bộ nhớ thị giác hồi quy cho nhiệm vụ robot phụ thuộc quan sát trong quá khứ. [[2026-12-01_radar_MemJev_Training_Jev_for_Hierar|nguồn]]
- WhatIf: world model phản thực tế trên đồ thị nhân quả gắn với hành động cho thao tác robot — so sánh kết quả của các hành động khác nhau trong cùng một tình huống. [[2026-11-28_radar_WhatIf_Counterfactual_World_Mo|nguồn]]
- SealedLoop: giám khảo nằm ngoài vòng lặp cho chính sách VLA/embodied tự cải thiện — giám khảo chọn trong cùng vòng thì bằng chứng không độc lập với chính sách. [[2026-11-28_radar_Keep_or_Roll_Back_Out-of-Loop_|nguồn]]
- SuperMimic: học theo dõi chuyển động toàn thân điều khiển bằng hàng trăm cơ nhanh hơn nhờ world model khả vi — bộ điều khiển hiện tốn hàng giờ tới hàng ngày GPU. [[2026-11-27_radar_Fast_Muscle-Driven_Whole-Body_|nguồn]]
- RoboBuilder: benchmark coding agent [[Radar — Robot học — world model phản thực tế, tự cải thiện VLA, đồng thiết kế robot|đồng thiết kế]] phần cứng và chương trình robot từ linh kiện chuẩn, động cơ và phần in 3D — thiết kế qua mô phỏng được chế tạo thật, phản hồi bằng video. [[2026-11-21_radar_RoboBuilder_Agentic_Robot_Co-D|nguồn]]
- 'Thành công ảo, thất bại thầm lặng': kiểm toán bộ kiểm thành công viết tay trong benchmark thao tác robot mô phỏng — chính sách học được có thể 'đạt' theo cách bộ kiểm không lường trước, hoặc làm đúng mà bị chấm trượt. [[2026-11-21_radar_Phantom_Success_Silent_Failure|nguồn]]
- MAWAM: [[Radar — Robot, AI Thể hóa & Bộ nhớ Mô hình Thế giới|world-action model]] đa agent cho [[Radar — Robot học — world model phản thực tế, tự cải thiện VLA, đồng thiết kế robot|thao tác phối hợp]] — mỗi động tác của một robot làm đổi thế giới mà đồng đội phải hành động trong đó. [[2026-11-21_radar_MAWAM_A_Multi-Agent_World-Acti|nguồn]]
- ROAM: nối suy luận thị giác–ngôn ngữ cấp cao với điều khiển chuyển động học được cho robot chân điều hướng ngoài thực địa. [[2026-11-21_radar_Bridging_vision-language_reaso|nguồn]]

**🔄 Bổ sung 2026-12-04:**
2 bài arXiv (3/12) về học chính sách robot và [[Radar — Điều hướng và điều khiển robot tự hành|UAV]].

- [[Radar — Robot học — world model phản thực tế, tự cải thiện VLA, đồng thiết kế robot|CHORD]]: tái dùng chuỗi khử nhiễu ngoài chính sách để huấn luyện [[Radar — Robot học — world model phản thực tế, tự cải thiện VLA, đồng thiết kế robot|diffusion policy]] tiết kiệm mẫu; DPPO sụp còn 0,05 thành công trên robomimic TRANSPORT với 10 môi trường song song [[2026-12-03_radar_CHORD_Rollout-Free_Off-Policy_|nguồn]]
- [[Radar — Robot học — world model phản thực tế, tự cải thiện VLA, đồng thiết kế robot|CoLSI]]: benchmark cho [[Radar — Robot học — world model phản thực tế, tự cải thiện VLA, đồng thiết kế robot|UAV hạ cánh]] phối hợp — nhận mốc và ước lượng độ nghiêng bề mặt, vì mặt nghiêng gây trượt, lật, va cánh quạt [[2026-12-03_radar_CoLSI_A_benchmark_for_cooperat|nguồn]]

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
- [[Radar — Robot, AI Thể hóa & Bộ nhớ Mô hình Thế giới]]
- [[Radar — Trí tuệ Nhân tạo Tương tác, Robot và Hệ thống Multi-Agent]]
- [[Radar — 1. Hệ thống AI cho Robot & Điều khiển thực tế]]