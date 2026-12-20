---
type: note
aliases:
- PsiLogic
- Normalized Rewards
- BACON
- PriorProof
- JUMP
- Weights to Words
source_count: 11
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-20'
---

# Nghiên cứu Tối ưu hóa, Căn chỉnh & Đánh giá LLM

> 🔬 Nghiên cứu · 11 nguồn · 🗓 🆕 Mới 2026-07-22

## Điểm chính

- PsiLogic tối ưu hóa thuật toán Adam bằng cách thêm thuật ngữ triệt tiêu chủ động (Active Cancellation Term) giúp huấn luyện ổn định mà không cần tinh chỉnh lịch trình thủ công.
- Phương pháp "Normalized Rewards" giúp ngăn chặn tình trạng quá tối ưu hóa (over-optimization) trong các thuật toán căn chỉnh trực tiếp (DPO, SimPO).
- BACON đề xuất quy trình hiệu chuẩn AI Judge bằng nhãn của con người để giảm thiểu sai lệch trong đánh giá mô hình.
- JUMP giới thiệu phương pháp tấn công suy luận thành viên (MIA) hiệu quả chỉ với một lượt quét trên các mô hình ngôn ngữ khuếch tán (dLLM).
- Các nghiên cứu khác giải quyết vấn đề đo lường độ mới của chứng minh toán học (PriorProof), phẫu thuật mạng chính xác (Exact Network Surgery), giảm thiểu tổn hại trên từng mẫu trong tối ưu hóa stochastic, dịch [[Radar — Anthropic hoãn huấn luyện mô hình mới và nâng mức rủi ro tự động hóa R&D AI|trọng số mô hình]] thành ngôn ngữ tự nhiên (Weights to Words), phát hiện ảo giác dựa trên entropy ngữ nghĩa, và định lượng độ [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|bất định]] trong bảng xếp hạng LLM (MMLU).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Nghiên cứu Tối ưu hóa, Căn chỉnh & Đánh giá LLM (chi tiết)|Nghiên cứu Tối ưu hóa, Căn chỉnh & Đánh giá LLM — chi tiết]]

## Nguồn (11)
- [[2026-07-21_radar_PriorProof_A_Point-in-Time_Mea|PriorProof: A Point-in-Time Measure of Technique Novelty for Formal Proofs]] · [link](https://arxiv.org/abs/2607.16997) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_JUMP_Single-Pass_Membership_In|JUMP: Single-Pass Membership Inference on Fine-Tuned Diffusion Language Models]] · [link](https://arxiv.org/abs/2607.16207) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_BACON_Budgeted_Human_Calibrati|BACON: Budgeted Human Calibration for Modeling and Evaluation with Multiple AI Judges]] · [link](https://arxiv.org/abs/2607.16239) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_PsiLogic_Chaos-Aware_Active_Ca|PsiLogic: Chaos-Aware Active Cancellation for Adam with a Fair Cross-Domain Benchmark]] · [link](https://arxiv.org/abs/2607.16268) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Normalized_Rewards_for_Prefere|Normalized Rewards for Preference Optimization]] · [link](https://arxiv.org/abs/2607.16240) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_K-IPO_Kendall-constrained_Impo|K-IPO: Kendall-constrained Importance Preserving Oversampling for Imbalanced Tabular Data]] · [link](https://arxiv.org/abs/2607.16478) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Exact_Network_Surgery_Function|Exact Network Surgery: Functional Invariance and Gradient Plasticity in Reactive Computational Graphs]] · [link](https://arxiv.org/abs/2607.16568) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Reducing_Per-Sample_Harm_in_St|Reducing Per-Sample Harm in Stochastic Optimization]] · [link](https://arxiv.org/abs/2607.16261) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_From_Weights_to_Words_Expressi|From Weights to Words: Expressing and Editing Preference Model Inferences in Natural Language]] · [link](https://arxiv.org/abs/2607.16232) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Diversity-Oriented_Fine-Tuning|Diversity-Oriented Fine-Tuning for Uncertainty-Based Hallucination Detection]] · [link](https://arxiv.org/abs/2607.16643) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Quantifying_Ranking_Uncertaint|Quantifying Ranking Uncertainty in LLM Benchmarks]] · [link](https://arxiv.org/abs/2607.16259) · 📅 Tue, 21 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Tiêu chuẩn hóa đánh giá và cải tiến quy trình tinh chỉnh học tăng cường cho LLM]]
- [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái]]
- [[Radar — Đánh giá, Benchmark và Đo lường Năng lực LLM-MLLM (chi tiết)]]
- [[Radar — Nghiên cứu AI- Tối ưu hóa hiệu năng, nén token và phục vụ mô hình (LLM Serving & (chi tiết)]]
- [[Radar — Các tiến bộ kỹ thuật, tối ưu hóa hệ thống và thuật toán AI mới]]