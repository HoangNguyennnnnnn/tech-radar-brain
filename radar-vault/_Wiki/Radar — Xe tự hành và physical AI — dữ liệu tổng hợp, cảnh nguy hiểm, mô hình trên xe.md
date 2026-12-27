---
type: note
aliases:
- xe tự hành
- physical AI
- NVIDIA Cosmos
- Alpamayo 2
- kịch bản nguy hiểm
- Alpamayo
- VLA lái xe
- Scenic
- LiDAR
- cảnh tai nạn
source_count: 16
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-27'
---

# Xe tự hành và physical AI — dữ liệu tổng hợp, cảnh nguy hiểm, mô hình trên xe

> 🔬 Nghiên cứu · 16 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Dữ liệu cho tình huống hiếm: NVIDIA Cosmos tạo bộ dữ liệu physical AI chỉ với hai prompt, gồm cả cảnh lỗi, sự cố ban đêm [[2026-11-21_radar_Build_Training-Ready_Physical_|nguồn]]; CriticalScenes sinh kịch bản lái nguy hiểm chân thực quy mô lớn [[2026-11-27_radar_CriticalScenes_Scalable_Photor|nguồn]]; agent mô phỏng xe do người lái có tương tác nguy cơ cao [[2026-11-27_radar_A_Generative_AI_Agent_to_Emula|nguồn]].
- Đưa mô hình lên xe: [[NVIDIA]] Alpamayo 2 thu nhỏ mô hình suy luận vừa giới hạn tính toán và độ trễ trên xe [[2026-11-21_radar_Running_AV_Reasoning_Models_Wi|nguồn]]; chạy [[Radar — Giải pháp AI biên trên nền tảng phần cứng NVIDIA Jetson|Cosmos 3]] Nano trên thiết bị cục bộ [[2026-11-25_radar_How_to_Run_NVIDIA_Cosmos_3_on_|nguồn]].
- Kiểm chứng và giải thích: attention không phản ánh tác động nhân quả của đầu vào lên quyết định lái [[2026-11-21_radar_Attention_Is_Not_Relevance_Cha|nguồn]]; chưng cất chính sách RL tự chơi thành bộ điều khiển có ràng buộc (DiffMPC) [[2026-11-21_radar_From_Self-Play_RL_to_Constrain|nguồn]]; khảo sát an ninh của RL cho lái tự động [[2026-11-21_radar_Security_of_Deep_Reinforcement|nguồn]].
- Nhận thức: dự đoán thực thể dạng BEV [[2026-11-21_radar_BEVPredFormer_Spatio-temporal_|nguồn]]; nhận dạng hành động của xe từ video lái [[2026-11-27_radar_Fine-Grained_Ego-Vehicle_Actio|nguồn]].
- Cảnh nguy hiểm: suy luận ngược từ tai nạn thật để học lái phòng thủ [[2026-12-03_radar_Abductive_Real-Crash_Elicitati|nguồn]]; agent sinh kịch bản thử nghiệm bằng ngôn ngữ Scenic (Loop2Scenic) [[2026-12-03_radar_Loop2Scenic_A_Self-Refining_Ag|nguồn]].
- VLA lái xe mã nguồn mở mắc lỗi có hệ thống ở cảnh khó; tự chưng cất với thông tin đặc quyền để sửa [[2026-12-03_radar_Learning_from_Failures_via_Pri|nguồn]].
- Nhận thức và bản sao số: phát hiện lề, vạch, mặt đường từ một lần quét [[Radar — Hệ thống điều hướng địa hình tự chủ ZETA-NAV sử dụng VLM và LiDAR|LiDAR]] [[2026-12-03_radar_CuLaG-Net_An_Ultra_Fast_Physic|nguồn]]; dựng cảnh lái 4D tự giám sát [[2026-12-03_radar_Towards_Self-Supervised_Genera|nguồn]].
- [[NVIDIA]] mở rộng Alpamayo sang robot hình người, xe công nghiệp và robot di động tự hành [[2026-12-03_radar_Enable_Reasoning-Based_Robotic|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Xe tự hành và physical AI — dữ liệu tổng hợp, cảnh nguy hiểm, mô hình trên xe (chi tiết)|Xe tự hành và physical AI — dữ liệu tổng hợp, cảnh nguy hiểm, mô hình trên xe — chi tiết]]

## Nguồn (16)
- [[2026-12-03_radar_Abductive_Real-Crash_Elicitati|Abductive Real-Crash Elicitation for Egocentric Safe Planning]] · [link](https://arxiv.org/abs/2612.03231) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Learning_from_Failures_via_Pri|Learning from Failures via Privileged Self-Distillation in VLAs for Autonomous Driving]] · [link](https://arxiv.org/abs/2612.02720) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Loop2Scenic_A_Self-Refining_Ag|Loop2Scenic: A Self-Refining Agentic Framework with Closed-Loop Visual Feedback for Multimodal Safety-Critical Driving Scenario Generation]] · [link](https://arxiv.org/abs/2612.02878) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_CuLaG-Net_An_Ultra_Fast_Physic|CuLaG-Net: An Ultra Fast, Physically Grounded Network for Joint Curb, Lane, and Ground Detection from LiDAR]] · [link](https://arxiv.org/abs/2612.02816) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Towards_Self-Supervised_Genera|Towards Self-Supervised, Generalizable and Decomposable 4D Driving Scene Reconstruction]] · [link](https://arxiv.org/abs/2612.02742) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Enable_Reasoning-Based_Robotic|Enable Reasoning-Based Robotic Navigation with NVIDIA Alpamayo]] · [link](https://developer.nvidia.com/blog/enable-reasoning-based-robotic-navigation-with-nvidia-alpamayo/) · 📅 2026-12-03T16:07:19Z
- [[2026-11-27_radar_Fine-Grained_Ego-Vehicle_Actio|Fine-Grained Ego-Vehicle Action Recognition from Driving Video]] · [link](https://arxiv.org/abs/2611.33654) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_CriticalScenes_Scalable_Photor|CriticalScenes: Scalable Photorealistic Critical-Scenario Generation for Closed-Loop Driving Adaptation]] · [link](https://arxiv.org/abs/2611.33255) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_A_Generative_AI_Agent_to_Emula|A Generative AI Agent to Emulate Interactive Human-driven Vehicles for Automated Driving Testing in Urban Areas]] · [link](https://arxiv.org/abs/2611.31797) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Security_of_Deep_Reinforcement|Security of Deep Reinforcement Learning for Autonomous Driving: A Survey]] · [link](https://arxiv.org/abs/2212.06123) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_From_Self-Play_RL_to_Constrain|From Self-Play RL to Constrained Control: Distilling DiffMPC Students with DAgger]] · [link](https://arxiv.org/abs/2611.25197) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_BEVPredFormer_Spatio-temporal_|BEVPredFormer: Spatio-temporal Attention for BEV Instance Prediction in Autonomous Driving]] · [link](https://arxiv.org/abs/2604.02930) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Attention_Is_Not_Relevance_Cha|Attention Is Not Relevance: Challenging the Causality of Attention in Autonomous Driving]] · [link](https://arxiv.org/abs/2611.24051) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-25_radar_How_to_Run_NVIDIA_Cosmos_3_on_|How to Run NVIDIA Cosmos 3 on Local AI Devices Using Hugging Face Diffusers]] · [link](https://developer.nvidia.com/blog/how-to-run-nvidia-cosmos-3-on-local-ai-devices-using-hugging-face-diffusers/) · 📅 2026-11-24T18:44:13Z
- [[2026-11-21_radar_Build_Training-Ready_Physical_|Build Training-Ready Physical AI Datasets with Two Prompts in NVIDIA Cosmos]] · [link](https://developer.nvidia.com/blog/build-training-ready-physical-ai-datasets-with-two-prompts-in-nvidia-cosmos/) · 📅 2026-11-18T20:02:38Z
- [[2026-11-21_radar_Running_AV_Reasoning_Models_Wi|Running AV Reasoning Models Within Onboard Compute and Latency Limits]] · [link](https://developer.nvidia.com/blog/running-av-reasoning-models-within-onboard-compute-and-latency-limits/) · 📅 2026-11-16T16:47:18Z

## Liên quan
- [[Radar — Thử nghiệm thực tế rủi ro va chạm của VLA Alpamayo 2 Edge trong điều hướng robot]]
- [[Radar — Mô phỏng vật lý và thiết kế công nghiệp bằng AI]]