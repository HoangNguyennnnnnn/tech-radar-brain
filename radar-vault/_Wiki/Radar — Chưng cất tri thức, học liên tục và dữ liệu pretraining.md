---
aliases:
- chưng cất on-policy
- học liên tục
- quên
- search-native pretraining
- MoE
- chưng cất mạch suy luận
- LoRA
- học tăng dần
source_count: 14
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-04'
---

# Chưng cất tri thức, học liên tục và dữ liệu pretraining

> 🔬 Nghiên cứu · 14 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Chưng cất: [[Radar — Huấn luyện agent bằng học tăng cường — phần thưởng, dữ liệu SFT, thời gian thực|on-policy]] từ nhiều chuyên gia đa phương thức — khởi tạo học trò tốt là then chốt [[2026-11-28_radar_Strong_Starts_Simple_Recipes_U|nguồn]]; prefix replay cho agent dài hạn [[2026-11-28_radar_Collect_for_Coverage_Replay_wi|nguồn]]; chiếu vector CoT giữa hai mô hình đóng băng [[2026-11-28_radar_Lightweight_Reasoning_Transfer|nguồn]]; tách logit tránh chuyển giao âm xuyên phương thức [[2026-11-21_radar_TALD_Transferability-Aware_Log|nguồn]].
- Quên khi [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] có hai thang thời gian: hành vi bị ức chế nhanh, biểu diễn trôi chậm [[2026-11-27_radar_Two_Timescales_of_Forgetting_i|nguồn]]; học tuần tự khái niệm cho [[Radar — Gộp mô hình và fine-tune tiết kiệm tham số|học liên tục]] [[2026-11-27_radar_Sequentially_Acquiring_Concept|nguồn]].
- Dữ liệu: đưa năng lực dùng công cụ tìm kiếm vào ngay pretraining [[2026-11-24_radar_Search_From_the_Start_Search-N|nguồn]]; phân bổ dữ liệu theo lý thuyết trò chơi cho expert MoE [[2026-11-21_radar_Game-Theoretic_Data_Allocation|nguồn]]; sinh miền cho học liên kết một lượt [[2026-11-21_radar_Training-Free_Domain_Generatio|nguồn]].
- Chưng cất mạch suy luận bên trong thay vì chỉ khớp đầu ra [[2026-12-03_radar_Distilling_Model-Inherent_Reas|nguồn]].
- Quên khi học tiếp: kiểm tra lại chỉ báo quên khi [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] LoRA bằng cách đổi optimizer [[2026-12-03_radar_What_Predicts_Forgetting_in_Lo|nguồn]]; LoRA lõi [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tiến hoá]] cho học tăng dần lớp [[2026-12-03_radar_ECR-LoRA_Evolving_Core_LoRA_an|nguồn]]; trộn chuyên gia theo độ tự tin cho [[Radar — Gộp mô hình và fine-tune tiết kiệm tham số|học liên tục]] đa phương thức [[2026-12-03_radar_Mixing_Expertise_with_Confiden|nguồn]].
- Nhãn khan hiếm nên đưa vào lúc nào khi tiền huấn luyện tương phản [[2026-12-03_radar_Where_Do_Scarce_Labels_Belong_|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining (chi tiết)|Chưng cất tri thức, học liên tục và dữ liệu pretraining — chi tiết]]

## Nguồn (14)
- [[2026-12-03_radar_Distilling_Model-Inherent_Reas|Distilling Model-Inherent Reasoning Circuit for Large Language Models]] · [link](https://arxiv.org/abs/2612.03091) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_ECR-LoRA_Evolving_Core_LoRA_an|ECR-LoRA: Evolving Core LoRA and Complementary Residual LoRAs for Class-Incremental Learning]] · [link](https://arxiv.org/abs/2612.02986) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_What_Predicts_Forgetting_in_Lo|What Predicts Forgetting in LoRA Fine-Tuning Across Optimizers]] · [link](https://arxiv.org/abs/2612.02912) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Mixing_Expertise_with_Confiden|Mixing Expertise with Confidence: A Mixture of Experts Framework for Robust Multi-Modal Continual Learning]] · [link](https://arxiv.org/abs/2612.03084) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Where_Do_Scarce_Labels_Belong_|Where Do Scarce Labels Belong? Evaluating Contrastive Pretraining under Equal Compute and Realistic Label Budgets]] · [link](https://arxiv.org/abs/2612.02929) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_Strong_Starts_Simple_Recipes_U|Strong Starts, Simple Recipes: Unified Multi-Teacher On-Policy Distillation from Multimodal Specialists]] · [link](https://arxiv.org/abs/2611.34397) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Lightweight_Reasoning_Transfer|Lightweight Reasoning Transfer via Chain-of-Thought Vector Projection]] · [link](https://arxiv.org/abs/2611.34183) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Collect_for_Coverage_Replay_wi|Collect for Coverage, Replay with Evidence: Adaptive and Efficient On-Policy Distillation for Long-Horizon Agents]] · [link](https://arxiv.org/abs/2611.34756) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Two_Timescales_of_Forgetting_i|Two Timescales of Forgetting in Fine-tuning of Language Models: Fast Behavioral Suppression and Slow Representational Drift]] · [link](https://arxiv.org/abs/2611.33302) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Sequentially_Acquiring_Concept|Sequentially Acquiring Concept Knowledge to Guide Continual Learning]] · [link](https://arxiv.org/abs/2611.33399) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Search_From_the_Start_Search-N|Search From the Start: Search-Native Pretraining for Language Models]] · [link](https://arxiv.org/abs/2611.26809) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Training-Free_Domain_Generatio|Training-Free Domain Generation for One-Shot Federated Learning with Server-Side Pre-trained Diffusion Models]] · [link](https://arxiv.org/abs/2611.23908) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_TALD_Transferability-Aware_Log|TALD: Transferability-Aware Logit Disentanglement for Cross-Modal Knowledge Distillation]] · [link](https://arxiv.org/abs/2611.25126) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Game-Theoretic_Data_Allocation|Game-Theoretic Data Allocation for Expert Specialization and Routing]] · [link](https://arxiv.org/abs/2611.25167) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Học máy Nâng cao, Học Tăng cường và Điều độ Hệ thống]]