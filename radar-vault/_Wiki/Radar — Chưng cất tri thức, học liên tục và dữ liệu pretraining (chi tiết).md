---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-03
status: draft
source_count: 9
---

# Chưng cất tri thức, học liên tục và dữ liệu pretraining — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining]] · 9 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

9 bài arXiv về chưng cất, học liên tục và cách chia dữ liệu khi huấn luyện.

- Chưng cất on-policy từ nhiều mô hình chuyên gia đa phương thức: khởi tạo mô hình học trò tốt là then chốt, công thức đơn giản là đủ. [[2026-11-28_radar_Strong_Starts_Simple_Recipes_U|nguồn]]
- Chuyển năng lực suy luận từ mô hình lớn sang nhỏ bằng chiếu vector Chain-of-Thought giữa hai mô hình, giữ cả hai đóng băng. [[2026-11-28_radar_Lightweight_Reasoning_Transfer|nguồn]]
- Chưng cất on-policy thích ứng cho agent dài hạn: thu thập để phủ tình huống, phát lại có bằng chứng từ lịch sử (prefix replay) thay vì luôn chạy rollout mới tốn kém. [[2026-11-28_radar_Collect_for_Coverage_Replay_wi|nguồn]]
- Hai thang thời gian của quên khi fine-tune: hành vi bị ức chế nhanh, còn biểu diễn trôi chậm. [[2026-11-27_radar_Two_Timescales_of_Forgetting_i|nguồn]]
- Học tuần tự tri thức khái niệm để dẫn dắt học liên tục, cân bằng giữa tiếp thu mới và giữ kiến thức cũ. [[2026-11-27_radar_Sequentially_Acquiring_Concept|nguồn]]
- Search-Native Pretraining: đưa năng lực dùng công cụ tìm kiếm vào ngay từ pretraining thay vì chỉ thêm ở post-training. [[2026-11-24_radar_Search_From_the_Start_Search-N|nguồn]]
- Sinh miền không cần huấn luyện cho học liên kết một lượt nhờ mô hình khuếch tán phía server. [[2026-11-21_radar_Training-Free_Domain_Generatio|nguồn]]
- TALD: tách logit có nhận biết khả năng chuyển giao cho chưng cất tri thức xuyên phương thức, tránh chuyển giao âm. [[2026-11-21_radar_TALD_Transferability-Aware_Log|nguồn]]
- InflEns: phân bổ dữ liệu theo lý thuyết trò chơi để chuyên môn hoá expert, và dùng chính phân bổ đó để định tuyến lúc suy luận. [[2026-11-21_radar_Game-Theoretic_Data_Allocation|nguồn]]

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
