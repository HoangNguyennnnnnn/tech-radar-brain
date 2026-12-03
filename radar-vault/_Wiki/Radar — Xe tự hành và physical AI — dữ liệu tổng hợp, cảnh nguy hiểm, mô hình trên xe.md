---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["xe tự hành", "physical AI", "NVIDIA Cosmos", "Alpamayo 2", "kịch bản nguy hiểm"]
updated: 2026-12-03
status: draft
source_count: 10
---

# Xe tự hành và physical AI — dữ liệu tổng hợp, cảnh nguy hiểm, mô hình trên xe

> 🔬 Nghiên cứu · 10 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- Dữ liệu cho tình huống hiếm: NVIDIA Cosmos tạo bộ dữ liệu physical AI chỉ với hai prompt, gồm cả cảnh lỗi, sự cố ban đêm [[2026-11-21_radar_Build_Training-Ready_Physical_|nguồn]]; CriticalScenes sinh kịch bản lái nguy hiểm chân thực quy mô lớn [[2026-11-27_radar_CriticalScenes_Scalable_Photor|nguồn]]; agent mô phỏng xe do người lái có tương tác nguy cơ cao [[2026-11-27_radar_A_Generative_AI_Agent_to_Emula|nguồn]].
- Đưa mô hình lên xe: NVIDIA Alpamayo 2 thu nhỏ mô hình suy luận vừa giới hạn tính toán và độ trễ trên xe [[2026-11-21_radar_Running_AV_Reasoning_Models_Wi|nguồn]]; chạy Cosmos 3 Nano trên thiết bị cục bộ [[2026-11-25_radar_How_to_Run_NVIDIA_Cosmos_3_on_|nguồn]].
- Kiểm chứng và giải thích: attention không phản ánh tác động nhân quả của đầu vào lên quyết định lái [[2026-11-21_radar_Attention_Is_Not_Relevance_Cha|nguồn]]; chưng cất chính sách RL tự chơi thành bộ điều khiển có ràng buộc (DiffMPC) [[2026-11-21_radar_From_Self-Play_RL_to_Constrain|nguồn]]; khảo sát an ninh của RL cho lái tự động [[2026-11-21_radar_Security_of_Deep_Reinforcement|nguồn]].
- Nhận thức: dự đoán thực thể dạng BEV [[2026-11-21_radar_BEVPredFormer_Spatio-temporal_|nguồn]]; nhận dạng hành động của xe từ video lái [[2026-11-27_radar_Fine-Grained_Ego-Vehicle_Actio|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Xe tự hành và physical AI — dữ liệu tổng hợp, cảnh nguy hiểm, mô hình trên xe (chi tiết)|Xe tự hành và physical AI — dữ liệu tổng hợp, cảnh nguy hiểm, mô hình trên xe — chi tiết]]

## Nguồn (10)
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
