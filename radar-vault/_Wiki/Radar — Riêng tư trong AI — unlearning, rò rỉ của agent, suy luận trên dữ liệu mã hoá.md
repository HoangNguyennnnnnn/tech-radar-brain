---
type: note
aliases:
- riêng tư
- unlearning
- mã hoá đồng cấu
- riêng tư vi phân
- rò rỉ dữ liệu
- Teacher Replay
- federated learning
- ẩn danh khuôn mặt
source_count: 11
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-17'
---

# Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá

> 🔬 Nghiên cứu · 11 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Rò rỉ qua agent: agent deep research vừa đọc tài liệu nội bộ vừa truy vấn web có thể làm lộ thông tin nhạy cảm qua truy vấn, hiệu ứng ghép mảnh làm rủi ro tăng (MosaicLeaks) [[2026-11-21_radar_MosaicLeaks_Privacy_Risks_in_Q|nguồn]].
- Kiểm toán việc quên: điểm suy luận thành viên ~0,5 chỉ có nghĩa nếu tập so sánh đúng [[2026-11-27_radar_Deletion_You_Can_Check_Auditin|nguồn]]; unlearning ở mô hình ngôn ngữ khuếch tán [[2026-11-24_radar_Auditing_Post-Training_Unlearn|nguồn]]; [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]] theo lớp trong [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|học liên kết]] chia tách [[2026-11-21_radar_SplitReAlign_Partition-Aware_R|nguồn]]; ghi nhớ thông tin xuất hiện nhiều lần khi fine-tune [[2026-11-27_radar_Frequency-Conditioned_Privacy_|nguồn]].
- Kỹ thuật bảo vệ: Bel chạy Llama 3.1 8B trên dữ liệu mã hoá đồng cấu ở 1,7 token/giây (bản thử nghiệm) [[2026-12-01_radar_Homomorphic_encrypted_Llama_31|nguồn]]; in-context learning dạng bảng có riêng tư vi phân [[2026-11-21_radar_PriTabICL_Differentially_Priva|nguồn]]; tối ưu chính sách riêng tư vi phân [[2026-11-27_radar_Differentially_Private_Policy_|nguồn]].
- Người đóng góp prompt khó kiểm tra mô hình chưng cất có dùng prompt của mình không: các cách kiểm tra chỉ dựa vào prompt gần như ngang đoán mò; Teacher Replay đề xuất cách kiểm toán kiểm chứng được [[2026-12-03_radar_Teacher_Replay_Effective_and_V|nguồn]].
- Cá nhân hoá LLM kiểu liên kết không gom dữ liệu [[2026-12-03_radar_Federated_LLM_Personalization_|nguồn]]; bộ công cụ thu dữ liệu hoạt động người có làm mờ khuôn mặt (Track-It) [[2026-12-03_radar_Track-It_An_Open-Source_Toolki|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá (chi tiết)|Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá — chi tiết]]

## Nguồn (11)
- [[2026-12-03_radar_Teacher_Replay_Effective_and_V|Teacher Replay: Effective and Verifiable Auditing of Prompt Use in Distilled Language Models]] · [link](https://arxiv.org/abs/2612.02822) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Federated_LLM_Personalization_|Federated LLM Personalization: from Fine-Tuning to Non-Parametric Agent Adaptation]] · [link](https://arxiv.org/abs/2612.03187) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Track-It_An_Open-Source_Toolki|Track-It: An Open-Source Toolkit for Synchronized Multimodal Data Collection, Annotation, and Face Anonymization]] · [link](https://arxiv.org/abs/2612.02810) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_Frequency-Conditioned_Privacy_|Frequency-Conditioned Privacy Auditing of Fine-Tuned Language Models]] · [link](https://arxiv.org/abs/2611.31581) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Differentially_Private_Policy_|Differentially Private Policy Optimization in Linear MDPs with Adversarial Rewards]] · [link](https://arxiv.org/abs/2611.33469) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Deletion_You_Can_Check_Auditin|Deletion You Can Check: Auditing LLM Unlearning]] · [link](https://arxiv.org/abs/2611.33525) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Auditing_Post-Training_Unlearn|Auditing Post-Training Unlearning in Diffusion Language Models using Sparse Autoencoders]] · [link](https://arxiv.org/abs/2611.27652) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_SplitReAlign_Partition-Aware_R|SplitReAlign: Partition-Aware Representation Realignment for Split Federated Unlearning]] · [link](https://arxiv.org/abs/2611.25301) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_PriTabICL_Differentially_Priva|PriTabICL: Differentially Private Tabular In-Context Learning with Task-Aligned Cluster-Wise Synthesis]] · [link](https://arxiv.org/abs/2611.25073) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_MosaicLeaks_Privacy_Risks_in_Q|MosaicLeaks: Privacy Risks in Querying-in-the-Open for Deep Research Agents]] · [link](https://arxiv.org/abs/2605.30727) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-12-01_radar_Homomorphic_encrypted_Llama_31|Homomorphic encrypted Llama 3.1 8B at 1.7 tokens per second]] · [link](https://bel.belfortlabs.com/) · 📅 Mon, 30 Nov 2026 22:27:19 +0000

## Liên quan
- [[Radar — Bảo mật và ẩn danh dữ liệu trong nhật ký hoạt động của Agent AI]]
- [[Radar — Rủi ro rò rỉ thông tin định danh cá nhân trên các mô hình AI đa thức]]
- [[Radar — Rủi ro rò rỉ dữ liệu trong Machine Unlearning]]