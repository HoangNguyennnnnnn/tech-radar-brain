---
source_count: 14
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Chưng cất tri thức, học liên tục và dữ liệu pretraining — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining]] · 14 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

9 bài arXiv về chưng cất, học liên tục và cách chia dữ liệu khi huấn luyện.

- [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|Chưng cất on-policy]] từ nhiều mô hình chuyên gia đa phương thức: khởi tạo mô hình học trò tốt là then chốt, công thức đơn giản là đủ. [[2026-11-28_radar_Strong_Starts_Simple_Recipes_U|nguồn]]
- Chuyển năng lực suy luận từ mô hình lớn sang nhỏ bằng chiếu vector [[Radar — Phương pháp diễn giải AI — influence function, quy kết, nhân quả|Chain-of-Thought]] giữa hai mô hình, giữ cả hai đóng băng. [[2026-11-28_radar_Lightweight_Reasoning_Transfer|nguồn]]
- [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|Chưng cất on-policy]] thích ứng cho agent dài hạn: thu thập để phủ tình huống, phát lại có bằng chứng từ lịch sử (prefix replay) thay vì luôn chạy rollout mới tốn kém. [[2026-11-28_radar_Collect_for_Coverage_Replay_wi|nguồn]]
- Hai thang thời gian của [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]] khi [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]]: hành vi bị ức chế nhanh, còn biểu diễn trôi chậm. [[2026-11-27_radar_Two_Timescales_of_Forgetting_i|nguồn]]
- Học tuần tự tri thức khái niệm để dẫn dắt học liên tục, cân bằng giữa tiếp thu mới và giữ kiến thức cũ. [[2026-11-27_radar_Sequentially_Acquiring_Concept|nguồn]]
- [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|Search-Native Pretraining]]: đưa năng lực dùng công cụ tìm kiếm vào ngay từ pretraining thay vì chỉ thêm ở post-training. [[2026-11-24_radar_Search_From_the_Start_Search-N|nguồn]]
- Sinh miền không cần huấn luyện cho học liên kết một lượt nhờ mô hình khuếch tán phía server. [[2026-11-21_radar_Training-Free_Domain_Generatio|nguồn]]
- TALD: tách logit có nhận biết khả năng chuyển giao cho chưng cất tri thức xuyên phương thức, tránh chuyển giao âm. [[2026-11-21_radar_TALD_Transferability-Aware_Log|nguồn]]
- InflEns: phân bổ dữ liệu theo lý thuyết trò chơi để chuyên môn hoá expert, và dùng chính phân bổ đó để định tuyến lúc suy luận. [[2026-11-21_radar_Game-Theoretic_Data_Allocation|nguồn]]

**🔄 Bổ sung 2026-12-04:**
5 bài arXiv (3/12) về chưng cất, [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]] và học liên tục.

- [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|Chưng cất mạch suy luận]] bên trong của mô hình thầy sang mô hình trò, thay vì chỉ khớp phân phối đầu ra [[2026-12-03_radar_Distilling_Model-Inherent_Reas|nguồn]]
- ECR-LoRA: [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|học tăng dần]] lớp không cần lưu dữ liệu cũ cho ViT, dùng một LoRA lõi [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tiến hoá]] và các LoRA bổ sung [[2026-12-03_radar_ECR-LoRA_Evolving_Core_LoRA_an|nguồn]]
- Thuộc tính nào của bản cập nhật quyết định mức [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]] khi [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] LoRA: kiểm tra lại khẳng định 'KL là chỉ báo nhất quán' bằng cách đổi optimizer, giữ nguyên nhiệm vụ, mô hình, adapter [[2026-12-03_radar_What_Predicts_Forgetting_in_Lo|nguồn]]
- MoE cho học liên tục đa phương thức: khi số nhiệm vụ tăng, phần tham số chung thành nút cổ chai gây [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]]; đề xuất trộn chuyên gia theo độ tự tin [[2026-12-03_radar_Mixing_Expertise_with_Confiden|nguồn]]
- Nên đưa nhãn khan hiếm vào hàm mất mát tương phản hay đợi sau tiền huấn luyện không nhãn: so sánh công bằng khi cùng tính toán và đánh giá sát thực tế [[2026-12-03_radar_Where_Do_Scarce_Labels_Belong_|nguồn]]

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