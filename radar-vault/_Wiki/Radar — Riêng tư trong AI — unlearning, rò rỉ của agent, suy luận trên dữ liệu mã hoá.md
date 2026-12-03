---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["riêng tư", "unlearning", "mã hoá đồng cấu", "riêng tư vi phân", "rò rỉ dữ liệu"]
updated: 2026-12-03
status: draft
source_count: 8
---

# Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá

> 🔬 Nghiên cứu · 8 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- Rò rỉ qua agent: agent deep research vừa đọc tài liệu nội bộ vừa truy vấn web có thể làm lộ thông tin nhạy cảm qua truy vấn, hiệu ứng ghép mảnh làm rủi ro tăng (MosaicLeaks) [[2026-11-21_radar_MosaicLeaks_Privacy_Risks_in_Q|nguồn]].
- Kiểm toán việc quên: điểm suy luận thành viên ~0,5 chỉ có nghĩa nếu tập so sánh đúng [[2026-11-27_radar_Deletion_You_Can_Check_Auditin|nguồn]]; unlearning ở mô hình ngôn ngữ khuếch tán [[2026-11-24_radar_Auditing_Post-Training_Unlearn|nguồn]]; quên theo lớp trong học liên kết chia tách [[2026-11-21_radar_SplitReAlign_Partition-Aware_R|nguồn]]; ghi nhớ thông tin xuất hiện nhiều lần khi fine-tune [[2026-11-27_radar_Frequency-Conditioned_Privacy_|nguồn]].
- Kỹ thuật bảo vệ: Bel chạy Llama 3.1 8B trên dữ liệu mã hoá đồng cấu ở 1,7 token/giây (bản thử nghiệm) [[2026-12-01_radar_Homomorphic_encrypted_Llama_31|nguồn]]; in-context learning dạng bảng có riêng tư vi phân [[2026-11-21_radar_PriTabICL_Differentially_Priva|nguồn]]; tối ưu chính sách riêng tư vi phân [[2026-11-27_radar_Differentially_Private_Policy_|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá (chi tiết)|Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá — chi tiết]]

## Nguồn (8)
- [[2026-11-27_radar_Frequency-Conditioned_Privacy_|Frequency-Conditioned Privacy Auditing of Fine-Tuned Language Models]] · [link](https://arxiv.org/abs/2611.31581) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Differentially_Private_Policy_|Differentially Private Policy Optimization in Linear MDPs with Adversarial Rewards]] · [link](https://arxiv.org/abs/2611.33469) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Deletion_You_Can_Check_Auditin|Deletion You Can Check: Auditing LLM Unlearning]] · [link](https://arxiv.org/abs/2611.33525) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Auditing_Post-Training_Unlearn|Auditing Post-Training Unlearning in Diffusion Language Models using Sparse Autoencoders]] · [link](https://arxiv.org/abs/2611.27652) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_SplitReAlign_Partition-Aware_R|SplitReAlign: Partition-Aware Representation Realignment for Split Federated Unlearning]] · [link](https://arxiv.org/abs/2611.25301) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_PriTabICL_Differentially_Priva|PriTabICL: Differentially Private Tabular In-Context Learning with Task-Aligned Cluster-Wise Synthesis]] · [link](https://arxiv.org/abs/2611.25073) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_MosaicLeaks_Privacy_Risks_in_Q|MosaicLeaks: Privacy Risks in Querying-in-the-Open for Deep Research Agents]] · [link](https://arxiv.org/abs/2605.30727) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-12-01_radar_Homomorphic_encrypted_Llama_31|Homomorphic encrypted Llama 3.1 8B at 1.7 tokens per second]] · [link](https://bel.belfortlabs.com/) · 📅 Mon, 30 Nov 2026 22:27:19 +0000
