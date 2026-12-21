---
source_count: 34
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-12-21
---

# Mô hình Vision-Language-Action và chiến lược thao tác robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Vision-Language-Action và chiến lược thao tác robot]] · 34 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

# KẾT QUẢ:

- **[[Radar — Xu hướng Phát triển, Hiệu năng và Ứng dụng Mô hình AI (LLM)|Xu hướng phát triển]], Kiến trúc và Lập luận - Hành động:**
  - Trọng tâm nghiên cứu AI đang chuyển từ việc chỉ "nhìn và hiểu" sang "lập luận và hành động". Các mô hình Vision-Language-Action (VLA) đang được cải tiến để xử lý tác vụ dài hạn (long-horizon) thông qua kết hợp lập kế hoạch phân cấp và thực thi dựa trên ngôn ngữ.
  - Đang xuất hiện xu hướng nổi bật là dùng các mô hình ngôn ngữ để "lập trình" hoặc "hướng dẫn" robot, thay vì phải huấn luyện lại từ đầu.
  - Cải tiến biểu diễn thị giác tiên tiến: Thay vì dựa vào LLM lớn, việc sử dụng ViT tiền huấn luyện (DINO-v3 + PE-Spatial) làm xương sống giúp policy nắm bắt chính xác mối quan hệ không gian 3D.

- **Nâng cao Nhận thức và Khắc phục Lối tắt Thao tác:**
  - Xóa bỏ lối tắt ghi nhớ vị trí bàn: Các mô hình VLA thường có thói quen ghi nhớ tọa độ bàn cố định thay vì quan sát vật thể. Việc che tọa độ toàn cục bằng từ chỉ hướng tương đối (trái/phải/trên/dưới theo cổ tay) kết hợp bổ sung 18 phút chuyển động rỗng giúp nâng tỷ lệ thành công khi tráo vị trí vật thể từ 0% lên 67,8%.
  - Cơ chế nhận thức chủ động (Active Perception): Khi vật thể bị che khuất, thay vì đứng yên quan sát ở góc quay cố định, POGD và các cơ chế nhận thức chủ động cho phép VLA tự quyết định di chuyển camera ở cổ tay để thu thập chứng cứ thị giác trước khi thực hiện thao tác.

- **Tối ưu tốc độ suy luận, Giảm độ trễ, Lượng hóa và Phối hợp phần cứng:**
  - Khung hệ thống [[Radar — Mô hình Vision-Language-Action và chiến lược thao tác robot|Realtime-VLA TURBO]] giải bài toán "suy luận nhanh nhưng robot chạy chậm" bằng cách ổn định hình ảnh đầu vào, căn chỉnh nhịp độ chuyển động và điều khiển phản hồi lực, giúp tay máy nhặt đồ đạt tốc độ nhanh gấp 2,67 lần thao tác biểu diễn của con người.
  - Nghiên cứu DAWN loại bỏ chi phí chạy các mô hình sinh video đắt đỏ lúc thực thi bằng cách chỉ dùng World Model ở pha huấn luyện, đưa độ trễ từ 148,5 ms xuống 79,6 ms trên GPU RTX 4090.
  - Nhằm vượt qua rào cản lớn về độ trễ suy luận và tính an toàn trong thực tế, các nghiên cứu mới tập trung vào việc nén bộ nhớ KV (Key-Value) và tối ưu hóa chính sách truy vấn để giúp mô hình hoạt động hiệu quả trên các thiết bị có tài nguyên hạn chế.
  - Tối ưu hóa và lượng hóa phần cứng (EASE): Phương pháp EASE tính toán sự lan truyền nhiễu lượng hóa qua động học robot, giúp nén phần sinh hành động của VLA xuống độ chính xác thấp mà không làm suy giảm hiệu năng thao tác thực tế.

- **Tinh chỉnh lệnh, tính ổn định và Sim-to-Real:**
  - Lumo-2-PT giới thiệu phương pháp hậu huấn luyện (post-training) dựa trên thuật toán Bandit để phân bổ tỷ lệ học 15 loại hành động, cho phép robot thực hiện chính xác các câu lệnh chi tiết (vd: "dùng tay kẹp bên trái đặt lon nước vào ngăn giữa").
  - Mô hình INVAR tách biệt tính bất biến thị giác giúp robot kẹp gắp thực hiện zero-shot từ môi trường giả lập ra thực tế thành công tới 65% (so với 32% của các phương pháp Domain Randomization cũ).

- **Hợp tác đa robot và khắc phục lỗi:**
  - Khung ReScope-H hỗ trợ đội robot hợp tác khắc phục lỗi cục bộ (như cửa khép một phần hay hành lang bị chặn) thông qua việc phân tích đồ thị phụ thuộc kế hoạch thay vì phải lập lại kế hoạch toàn bộ từ đầu.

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