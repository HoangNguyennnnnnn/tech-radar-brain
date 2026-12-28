---
source_count: 25
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-28
---

# Công nghệ Robot và Điều khiển tự hành — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ Robot và Điều khiển tự hành]] · 25 nguồn · 🗓 2026-12-28

## Tổng hợp đầy đủ

# KẾT QUẢ (bản đã tích hợp)

*   **Điều khiển và thao tác robot (Manipulation):**
    *   Các nghiên cứu tập trung vào việc vượt qua giới hạn của các chính sách VLA (Vision-Language-Action) truyền thống vốn bị giới hạn bởi dữ liệu teleoperation chậm chạp.
    *   Các giải pháp mới như DexGS sử dụng dữ liệu tổng hợp để tiền huấn luyện.
    *   Các kiến trúc như MTC hay Factored Q-Chunking cho phép robot thực hiện các thao tác nhanh và chính xác hơn bằng cách tách biệt các phần điều khiển có tốc độ khác nhau.
    *   Việc tích hợp phản hồi lực ([[Radar — Công nghệ Robot và Điều khiển tự hành|ForceWorld]]) và các mô hình dự đoán động lực học giúp robot xử lý các tình huống tiếp xúc phức tạp mà chỉ dựa vào thị giác là không đủ.

*   **Điều hướng và nhận thức môi trường (Navigation & Perception):**
    *   Các tiến bộ tập trung vào việc giảm thiểu sai số tích lũy (drift) và tăng cường khả năng nhận thức môi trường.
    *   Việc sử dụng cơ sở hạ tầng thông minh làm mốc tham chiếu toàn cầu (VI-SLAM) và các kỹ thuật hợp nhất cảm biến tiên tiến (FoRC) giúp robot hoạt động ổn định hơn trong môi trường thực tế.
    *   Các khung làm việc như Canvas-VLN hay SahlMap cho phép robot lập kế hoạch dựa trên các mục tiêu không gian thay vì chỉ khớp tư thế, giúp tăng tính linh hoạt cho các robot có hình thái khác nhau.

## Nguồn (25)
- [[2026-12-23_radar_Enhancing_3D_Visual_SLAM_via_R|Enhancing 3D Visual SLAM via Roadside Infrastructure and Cloud-aggregated References]] · [link](https://arxiv.org/abs/2612.32457) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Foveated_Radar-Camera_Fusion_f|Foveated Radar-Camera Fusion for Long-Range Object Detection]] · [link](https://arxiv.org/abs/2612.31747) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Inspect-IL_Memory-Augmented_Im|Inspect-IL: Memory-Augmented Imitation Learning for Autonomous Infrastructure Inspection]] · [link](https://arxiv.org/abs/2612.32036) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Evidential-_and_Particle-Based|Evidential- and Particle-Based Drivable Dynamic Occupancy Grid]] · [link](https://arxiv.org/abs/2612.31585) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_3D_Value_Maps_from_Human_Demon|3D Value Maps from Human Demonstrations for Learning Scene-Aware Humanoid Locomotion]] · [link](https://arxiv.org/abs/2612.19342) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Active_Scene_Graphs_in_CORTEX_|Active Scene Graphs in CORTEX: a probabilistic cognitive architecture designed around active inference]] · [link](https://arxiv.org/abs/2612.17694) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Relative-PPP_Drift-Suppressed_|Relative-PPP: Drift-Suppressed Trajectory Estimation Using Error-Compensated Ionosphere-Free Time-Differenced Carrier Phase]] · [link](https://arxiv.org/abs/2612.32261) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Conscious_Frontier_Analysis_Mo|Conscious Frontier Analysis Model: Learning-Based Path Planning for PointGoal Navigation]] · [link](https://arxiv.org/abs/2612.29779) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_FLaME_Grounding_Large_Language|FLaME: Grounding Large Language Models for Embodied Reasoning of Spatial Processes]] · [link](https://arxiv.org/abs/2612.31692) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Canvas-VLN_From_Future_Plans_t|Canvas-VLN: From Future Plans to Execution-Grounded Memories for Vision-Language Navigation]] · [link](https://arxiv.org/abs/2612.29957) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Embodied_Visuo-Tactile_Intelli|Embodied Visuo-Tactile Intelligence in Robotics: From Predictive Perception and Active Learning to Robust Grasping and Manipulation]] · [link](https://arxiv.org/abs/2612.32233) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_ForceWorld_A_Force_World_Simul|ForceWorld: A Force World Simulator with Visual and Force Feedback]] · [link](https://arxiv.org/abs/2612.30334) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_DexSkydive_Real-Time_Computer-|DexSkydive: Real-Time Computer-Use Agents Steer In-Hand Manipulation through a Curve Dynamics Model]] · [link](https://arxiv.org/abs/2612.30130) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_DexPrism_Decoupling_Demonstrat|DexPrism: Decoupling Demonstration Futures into Latent Anticipation and Flow Correction for Dexterous VLAs]] · [link](https://arxiv.org/abs/2612.29869) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Dexterous_In-Hand_Reorientatio|Dexterous In-Hand Reorientation via Proprioceptive World Action Model]] · [link](https://arxiv.org/abs/2612.30207) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Hyper-Dynamic_Robot_Manipulati|Hyper-Dynamic Robot Manipulation]] · [link](https://arxiv.org/abs/2612.29536) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_AlignTac_Learning_Precise_Cont|AlignTac: Learning Precise Contact Geometry and Pose from Sparse Labels]] · [link](https://arxiv.org/abs/2612.20198) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Action-Free_Spatial_Supervisio|Action-Free Spatial Supervision Boosts Hand-Eye Generalization]] · [link](https://arxiv.org/abs/2612.19323) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_DexGS_Learning_Dynamic_Dextero|DexGS: Learning Dynamic Dexterous Grasping via Large-Scale Reverse Trajectory Pre-Training]] · [link](https://arxiv.org/abs/2612.18062) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_A_Generalist_via_Latent_Action|A Generalist via Latent Actions for Real-World Robot Manipulation]] · [link](https://arxiv.org/abs/2612.18079) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Fast_Online_Learning_for_Magne|Fast Online Learning for Magnetic Control]] · [link](https://arxiv.org/abs/2612.32465) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Code_as_Policies_via_Geometry-|Code as Policies via Geometry-Conditioned Branching and Evolution]] · [link](https://arxiv.org/abs/2612.30258) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Action-coordinate_world_models|Action-coordinate world models for precise control from offline data]] · [link](https://arxiv.org/abs/2612.29612) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_AcrossWAM20_A_Compact_Adapter-|AcrossWAM2.0: A Compact Adapter-Based Predictive Interface for Robot Policies]] · [link](https://arxiv.org/abs/2612.31402) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Factored_Q-Chunking|Factored Q-Chunking]] · [link](https://arxiv.org/abs/2612.30343) · 📅 Mon, 21 Dec 2026 00:00:00 -0500