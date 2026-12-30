---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-30
status: draft
source_count: 23
---

# Robot học và Điều khiển Embodied AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Robot học và Điều khiển Embodied AI]] · 23 nguồn · 🗓 2026-12-30

## Tổng hợp đầy đủ

Dưới đây là bản note tổng hợp tin công nghệ đã được tích hợp đầy đủ thông tin cũ và mới:

- **Mô hình thế giới & Hướng tiếp cận Text-free:** Lĩnh vực robot đang tiến tới việc sử dụng các mô hình thế giới (World Models) để dự đoán kết quả hành động trước khi thực thi. Các nghiên cứu như OneFlow hay JevBot cho thấy sự chuyển dịch sang các mô hình không cần suy luận văn bản (text-free) nhằm đạt tốc độ phản hồi cao.
- **Giải quyết sự phân mảnh bằng Codebase mở:** Xuất hiện xu hướng tạo ra các codebase mở (như StarVLA, OpenWAM, ORA) để giải quyết sự phân mảnh trong phát triển robot, cho phép thay thế linh hoạt các thành phần như backbone thị giác hoặc bộ giải mã hành động.
- **Điều khiển hiệu quả với VLM:** Các phương pháp mới như CRANE hay RIVE cho phép điều khiển robot hiệu quả mà không cần fine-tuning phức tạp, tận dụng khả năng suy luận của VLM để lập kế hoạch và sửa lỗi trong thời gian thực.
- **Đa cảm giác & Môi trường mô phỏng nâng cao:** 
  - Việc tích hợp dữ liệu xúc giác (Touch-AoE) và chuẩn hóa đánh giá (EmbodiGrade) là những bước tiến quan trọng để đưa robot từ môi trường mô phỏng vào thế giới thực.
  - Các benchmark mới như BEHAVIOR Humanoid cung cấp môi trường mô phỏng phức tạp hơn, thúc đẩy việc phát triển trí tuệ toàn thân cho robot.

## Nguồn (23)
- [[2026-12-30_radar_Look_Ahead_Together_Act_Locall|Look Ahead Together, Act Locally: Learning a Shared Predictive Brain for Multi-Robot Manipulation]] · [link](https://arxiv.org/abs/2612.45387) · 📅 2026-12-29T00:00:00.000Z
- [[2026-12-30_radar_Gamma-Zero_γ_0_A_Coarse-to-Fin|Gamma-Zero (γ_0): A Coarse-to-Fine World-Action Model for Humanoid Loco-Manipulation]] · [link](https://arxiv.org/abs/2612.44265) · 📅 2026-12-29T00:00:00.000Z
- [[2026-12-30_radar_StarVLA_A_Lego-like_Codebase_f|StarVLA: A Lego-like Codebase for Vision-Language-Action Model Developing]] · [link](https://arxiv.org/abs/2604.05014) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
- [[2026-12-30_radar_ORA_A_Controlled_Study_of_Scaf|ORA: A Controlled Study of Scaffolding and Action Abstraction for Open Robot-Use Agents]] · [link](https://arxiv.org/abs/2612.45193) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
- [[2026-12-30_radar_MidRobo_Verifiable_Data_Synthe|MidRobo: Verifiable Data Synthesis and Mid-Training for Embodied Coding Agents]] · [link](https://arxiv.org/abs/2612.43021) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
- [[2026-12-30_radar_CRANE_Training-Free_Robot_Mani|CRANE: Training-Free Robot Manipulation with a VLM Agent, One Wrist Camera, and One Demonstration per Object]] · [link](https://arxiv.org/abs/2612.42946) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
- [[2026-12-30_radar_BEHAVIOR_Humanoid_A_Large-scal|BEHAVIOR Humanoid: A Large-scale Loco-manipulation Simulation Benchmark for Whole-body Intelligence]] · [link](https://arxiv.org/abs/2612.44088) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
- [[2026-12-30_radar_StarVLA-alpha_Reducing_Complex|StarVLA-$\alpha$: Reducing Complexity in Vision-Language-Action Systems]] · [link](https://arxiv.org/abs/2604.11757) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
- [[2026-12-30_radar_RIVE_Can_Image_Editors_Learn_t|RIVE: Can Image Editors Learn to Act Across Worlds?]] · [link](https://arxiv.org/abs/2612.43755) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
- [[2026-12-30_radar_HapCap_Correcting_the_Haptic_K|HapCap: Correcting the Haptic Knowledge of a Vision-Language Model with a Few Human Haptic Attribute Ratings]] · [link](https://arxiv.org/abs/2612.44630) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
- [[2026-12-30_radar_Beyond_Validation_Loss_Coverag|Beyond Validation Loss: Coverage and Reliability Dynamics in Robot Policy Pretraining]] · [link](https://arxiv.org/abs/2611.01565) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
- [[2026-12-25_radar_Memor_Scaling_Flexible_Memory_|Memor: Scaling Flexible Memory Decoding for Spatial Intelligence]] · [link](https://arxiv.org/abs/2612.38632) · 📅 2026-12-24T00:00:00.000Z
- [[2026-12-25_radar_EmbodiGrade_Benchmarking_Embod|EmbodiGrade: Benchmarking Embodied Generalization from Lab Skills to Real-World Works]] · [link](https://arxiv.org/abs/2612.34004) · 📅 2026-12-24T00:00:00.000Z
- [[2026-12-25_radar_JevBot_Embodied_Decision_Model|JevBot: Embodied Decision Models as Efficient Robot-Use Agents]] · [link](https://arxiv.org/abs/2612.38446) · 📅 2026-12-24T00:00:00.000Z
- [[2026-12-25_radar_Touch-AoE_Joint_Tactile_and_Ge|Touch-AoE: Joint Tactile and Geometric Modeling of Egocentric Hand Manipulation]] · [link](https://arxiv.org/abs/2612.37032) · 📅 2026-12-24T00:00:00.000Z
- [[2026-12-25_radar_Parallelizing_Flows_for_One-Pa|Parallelizing Flows for One-Pass Action Generation]] · [link](https://arxiv.org/abs/2612.37079) · 📅 2026-12-24T00:00:00.000Z
- [[2026-12-25_radar_Roll-JEPA_Compressing_the_Worl|Roll-JEPA: Compressing the World Without Losing Control]] · [link](https://arxiv.org/abs/2612.37438) · 📅 2026-12-24T00:00:00.000Z
- [[2026-12-25_radar_Whole-Body_Coordination_in_Mob|Whole-Body Coordination in Mobile Manipulation: When, How, and to What End?]] · [link](https://arxiv.org/abs/2612.37522) · 📅 2026-12-23T00:00:00.000Z
- [[2026-12-25_radar_Mira-Action_Canonical_Visual_A|Mira-Action: Canonical Visual Action Maps for Robotic World Models]] · [link](https://arxiv.org/abs/2612.36781) · 📅 2026-12-23T00:00:00.000Z
- [[2026-12-25_radar_MoRA-World_A_World_Robots_Can_|MoRA-World: A World Robots Can Practice In]] · [link](https://arxiv.org/abs/2612.40964) · 📅 2026-12-25T00:00:00.000Z
- [[2026-12-25_radar_From_Parts_to_Sim_Bottom-Up_Au|From Parts to Sim: Bottom-Up Autoregressive Generation of Sim-Ready 3D Assets]] · [link](https://arxiv.org/abs/2612.39800) · 📅 2026-12-25T00:00:00.000Z
- [[2026-12-25_radar_HIVE_History-Initialized_Visuo|HIVE: History-Initialized Visuomotor Evolution with a Compact Visual Bottleneck for Robotic Manipulation]] · [link](https://arxiv.org/abs/2612.38369) · 📅 Thu, 24 Dec 2026 00:00:00 -0500
- [[2026-12-25_radar_Terrain-Aware_Whole-Body_MPC_f|Terrain-Aware Whole-Body MPC for Agile Quadrupedal Locomotion]] · [link](https://arxiv.org/abs/2612.38079) · 📅 Thu, 24 Dec 2026 00:00:00 -0500
