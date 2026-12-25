---
type: note
source_count: 24
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-25'
---

# Robot điều khiển và Điều hướng tự hành — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Robot điều khiển và Điều hướng tự hành]] · 24 nguồn · 🗓 2026-12-20

## Tổng hợp đầy đủ

# KẾT QUẢ (bản đã tích hợp)

Các nghiên cứu này giải quyết các thách thức về độ tin cậy trong môi trường thực tế. Nhóm nghiên cứu về điều khiển (1, 4) tập trung vào việc đảm bảo tính ổn định của hệ thống khi có nhiễu hoặc thay đổi cấu hình (như [[Radar — Robot điều khiển và Điều hướng tự hành|quadrotor]] gắn thêm cánh tay robot). Trong lĩnh vực điều khiển robot, xu hướng hiện nay là kết hợp mô hình vật lý truyền thống với học máy hiện đại; các nghiên cứu như DA-PHNO hay mô hình dự đoán tiêu thụ năng lượng (EC) cho thấy xu hướng tích hợp kiến thức vật lý vào mạng thần kinh để tăng độ chính xác.

Trong lĩnh vực điều hướng, các giải pháp như [[Radar — Robot điều khiển và Điều hướng tự hành|HeadFreeVLN]] (3) và DCTM-RRT (14) cho thấy xu hướng tách biệt giữa chính sách điều hướng và cơ chế vận hành vật lý để giảm thiểu sai số do nhiễu truyền động. Bên cạnh đó, các giải pháp như AnchorNav hay ATHENA cho thấy khả năng sử dụng mô hình ngôn ngữ lớn (VLM) để lập kế hoạch hành động mà không cần thiết kế riêng cho từng tác vụ.

Đặc biệt, các hệ thống đa robot đang được tối ưu hóa để phối hợp đẩy vật thể (11, 15) thông qua việc lựa chọn điểm tiếp xúc và phân bổ lực thay vì chỉ dựa vào các thuật toán học máy thuần túy. Ngoài ra, việc sử dụng tín hiệu âm thanh để nhận diện tiếp xúc (Acoustic Video) đang mở ra hướng đi mới cho các tác vụ lắp ráp hoặc cầm nắm mà [[Thị giác Máy tính]] thông thường bị hạn chế.

## Nguồn (24)
- [[2026-12-19_radar_Real-Time_Residual-Stabilized_|Real-Time Residual-Stabilized Cartesian Backbone Dynamics for Planar Tendon-Driven Continuum Robots]] · [link](https://arxiv.org/abs/2612.28708) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Online_Predictive_Coding_for_A|Online Predictive Coding for Adaptive Shape Control of Soft Robots]] · [link](https://arxiv.org/abs/2612.27250) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Exact_Input_Coupling_with_Boun|Exact Input Coupling with Bounded Drift Residuals: Koopman Modeling and Control of Quadrotors]] · [link](https://arxiv.org/abs/2612.28474) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Benchmarking_Deep_Reinforcemen|Benchmarking Deep Reinforcement Learning With Runtime Safety Monitoring for Cartesian Path Tracking of Free-Floating Space Robot Manipulators]] · [link](https://arxiv.org/abs/2612.27559) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Active_Endoscope_Control_for_B|Active Endoscope Control for Bimanual Handover:Action Feasibility and Lower Bounds on Motion]] · [link](https://arxiv.org/abs/2612.28394) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Ad_hoc_Protocols_with_Code-as-|Ad hoc Protocols with Code-as-Policy for Decentralized Multi-Robot Control]] · [link](https://arxiv.org/abs/2612.25186) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_AMPLIFIED_A_Modular_Toolchain_|AMPLIFIED: A Modular Toolchain for Evaluating Deliberative Planning and Verifiable Execution in Robotics]] · [link](https://arxiv.org/abs/2612.25167) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_DA-PHNO_Disturbance-Aware_Port|DA-PHNO: Disturbance-Aware Port-Hamiltonian Neural ODE for Quadrotor Dynamics Modeling under Wind]] · [link](https://arxiv.org/abs/2612.28078) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_An_Effective_Energy_Consumptio|An Effective Energy Consumption Prediction Model in Robot-assisted Additive Manufacturing Using Physics-informed LSTM Neural Network]] · [link](https://arxiv.org/abs/2612.28301) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_A_Lightweight_Model_with_Struc|A Lightweight Model with Structured Actuation Memory for Full-Centerline Prediction of a Tendon-Driven Continuum Robot]] · [link](https://arxiv.org/abs/2612.27980) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_GazeSafe_A_Multi-Arm_Simulatio|GazeSafe: A Multi-Arm Simulation Benchmark for Gaze-Guided Heavy-Load Assistance]] · [link](https://arxiv.org/abs/2612.23479) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_TORVIC_Passive_6-DoF_Tracking_|TORVIC: Passive 6-DoF Tracking of Novel Objects Under Fast Motion with RGB and Events]] · [link](https://arxiv.org/abs/2612.27560) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Language-Guided_Manipulation_P|Language-Guided Manipulation Planning with Implicit and Explicit Specifications]] · [link](https://arxiv.org/abs/2612.27959) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Evaluating_Foundation_Models_a|Evaluating Foundation Models and Language Reasoning over Explicit and Implicit Command Understanding for Indoor Navigation]] · [link](https://arxiv.org/abs/2612.27440) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Acoustic-Video_Perception_for_|Acoustic-Video Perception for Robot Manipulation with Occluded Contact Dynamics]] · [link](https://arxiv.org/abs/2612.28126) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Keeping_Features_in_View_Inter|Keeping Features in View: Interval-Certified Visibility and Convergence of Hybrid Visual Servoing Under Sampled-Data Control]] · [link](https://arxiv.org/abs/2612.17563) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_How_To_Integrate_Control_Barri|How To Integrate Control Barrier Functions into Reinforcement Learning for Safe Robot Navigation: A Comparative Study]] · [link](https://arxiv.org/abs/2612.17736) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_HeadFreeVLN_Bridging_Actuation|HeadFreeVLN: Bridging Actuation and Collision Gaps in Panoramic Vision-and-Language Navigation]] · [link](https://arxiv.org/abs/2612.18017) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Experimental_Validation_of_a_H|Experimental Validation of a Hybrid Geometric Computed Torque Controller for a Quadrotor with an Attached 2-DOF Robot Manipulator]] · [link](https://arxiv.org/abs/2612.18377) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_BENI_Parkour_Depth-Based_Obsta|BENI Parkour: Depth-Based Obstacle Crossing for a Wheel-Legged Robot]] · [link](https://arxiv.org/abs/2612.19655) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Multi-agent_Quadruped_Cooperat|Multi-agent Quadruped Cooperation: How Contact Choice and Team Size Affect Delivery]] · [link](https://arxiv.org/abs/2612.19599) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_DCTM-RRT_Distributed_and_Commu|DCTM-RRT: Distributed and Communication-Aware Temporal Memory-Based RRT Exploration for Multi-AGV in Unknown Environments]] · [link](https://arxiv.org/abs/2612.20025) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Collaborative_Pushing_with_Car|Collaborative Pushing with Car-Like Robots via Contact Multimodality]] · [link](https://arxiv.org/abs/2612.20315) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_ChassisHarness_Physics-Aware_S|ChassisHarness: Physics-Aware Safe Coordination of Autonomous Driving and Intelligent Chassis]] · [link](https://arxiv.org/abs/2612.19520) · 📅 Tue, 15 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Công nghệ Robot và Điều khiển tự hành]]