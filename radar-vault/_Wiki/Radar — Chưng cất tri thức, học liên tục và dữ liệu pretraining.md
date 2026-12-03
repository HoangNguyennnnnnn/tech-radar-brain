---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["chưng cất on-policy", "học liên tục", "quên", "search-native pretraining", "MoE"]
updated: 2026-12-03
status: draft
source_count: 9
---

# Chưng cất tri thức, học liên tục và dữ liệu pretraining

> 🔬 Nghiên cứu · 9 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- Chưng cất: on-policy từ nhiều chuyên gia đa phương thức — khởi tạo học trò tốt là then chốt [[2026-11-28_radar_Strong_Starts_Simple_Recipes_U|nguồn]]; prefix replay cho agent dài hạn [[2026-11-28_radar_Collect_for_Coverage_Replay_wi|nguồn]]; chiếu vector CoT giữa hai mô hình đóng băng [[2026-11-28_radar_Lightweight_Reasoning_Transfer|nguồn]]; tách logit tránh chuyển giao âm xuyên phương thức [[2026-11-21_radar_TALD_Transferability-Aware_Log|nguồn]].
- Quên khi fine-tune có hai thang thời gian: hành vi bị ức chế nhanh, biểu diễn trôi chậm [[2026-11-27_radar_Two_Timescales_of_Forgetting_i|nguồn]]; học tuần tự khái niệm cho học liên tục [[2026-11-27_radar_Sequentially_Acquiring_Concept|nguồn]].
- Dữ liệu: đưa năng lực dùng công cụ tìm kiếm vào ngay pretraining [[2026-11-24_radar_Search_From_the_Start_Search-N|nguồn]]; phân bổ dữ liệu theo lý thuyết trò chơi cho expert MoE [[2026-11-21_radar_Game-Theoretic_Data_Allocation|nguồn]]; sinh miền cho học liên kết một lượt [[2026-11-21_radar_Training-Free_Domain_Generatio|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining (chi tiết)|Chưng cất tri thức, học liên tục và dữ liệu pretraining — chi tiết]]

## Nguồn (9)
- [[2026-11-28_radar_Strong_Starts_Simple_Recipes_U|Strong Starts, Simple Recipes: Unified Multi-Teacher On-Policy Distillation from Multimodal Specialists]] · [link](https://arxiv.org/abs/2611.34397) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Lightweight_Reasoning_Transfer|Lightweight Reasoning Transfer via Chain-of-Thought Vector Projection]] · [link](https://arxiv.org/abs/2611.34183) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Collect_for_Coverage_Replay_wi|Collect for Coverage, Replay with Evidence: Adaptive and Efficient On-Policy Distillation for Long-Horizon Agents]] · [link](https://arxiv.org/abs/2611.34756) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Two_Timescales_of_Forgetting_i|Two Timescales of Forgetting in Fine-tuning of Language Models: Fast Behavioral Suppression and Slow Representational Drift]] · [link](https://arxiv.org/abs/2611.33302) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Sequentially_Acquiring_Concept|Sequentially Acquiring Concept Knowledge to Guide Continual Learning]] · [link](https://arxiv.org/abs/2611.33399) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Search_From_the_Start_Search-N|Search From the Start: Search-Native Pretraining for Language Models]] · [link](https://arxiv.org/abs/2611.26809) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Training-Free_Domain_Generatio|Training-Free Domain Generation for One-Shot Federated Learning with Server-Side Pre-trained Diffusion Models]] · [link](https://arxiv.org/abs/2611.23908) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_TALD_Transferability-Aware_Log|TALD: Transferability-Aware Logit Disentanglement for Cross-Modal Knowledge Distillation]] · [link](https://arxiv.org/abs/2611.25126) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Game-Theoretic_Data_Allocation|Game-Theoretic Data Allocation for Expert Specialization and Routing]] · [link](https://arxiv.org/abs/2611.25167) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
