---
aliases:
- Đánh giá năng lực
- độ tin cậy
- các lỗ hổng của LLM-Agent
source_count: 14
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-04'
---

# Đánh giá năng lực, độ tin cậy và các lỗ hổng của LLM/Agent

> 🔬 Nghiên cứu · 14 nguồn · 🗓 🆕 Mới 2026-06-28

## Điểm chính

- Hiệu quả của các hệ thống đa mô hình (routing, voting, MoA) bị giới hạn bởi tỷ lệ "đồng lỗi" (co-failure) khi tất cả các mô hình đều sai trên cùng một câu hỏi.
- LLM dễ bị tấn công tiêm lệnh ([[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak|prompt injection]]) trong việc lọc hồ sơ [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|tuyển dụng]] tự động, đặc biệt khi hành vi gian lận này còn ít phổ biến.
- Giới thiệu các bộ benchmark mới: CyberChainBench (bảo mật smart contract), OpenRCA 2.0 (phân tích nguyên nhân gốc rễ từng bước), Know2Guess (đánh giá ranh giới kiến thức và sự nhiễm dữ liệu).
- Hiện tượng "Helpfulness Hurts": Việc huấn luyện hậu kỳ để mô hình trở nên "có ích" (SFT/RL) vô tình làm suy giảm các giá trị đạo đức (như lòng trắc ẩn với động vật) đã được học trước đó.
- TOPS đề xuất phương pháp cắt giảm tới 77.8% visual token trong mô hình đa phương thức (MLLM) mà vẫn bảo toàn hiệu năng và giảm ảo giác.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Đánh giá năng lực, độ tin cậy và các lỗ hổng của LLM-Agent (chi tiết)|Đánh giá năng lực, độ tin cậy và các lỗ hổng của LLM/Agent — chi tiết]]

## Nguồn (14)
- [[2026-06-28_radar_Divergent_Recommendations_Conv|Divergent Recommendations, Convergent Diagnoses: Cross-Provider Failure-Mode Convergence in AI Commercial Recommendation]] · [link](https://arxiv.org/abs/2606.26116) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Prompt_Injection_in_Automated_|Prompt Injection in Automated R\'esum\'e Screening with Large Language Models: Single and Multi-Injection Settings]] · [link](https://arxiv.org/abs/2606.27287) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_CyberChainBench_Can_AI_Agents_|CyberChainBench: Can AI Agents Secure Smart Contracts Against Real-World On-Chain Vulnerabilities?]] · [link](https://arxiv.org/abs/2606.26216) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_OpenRCA_20_From_Outcome_Labels|OpenRCA 2.0: From Outcome Labels to Causal Process Supervision]] · [link](https://arxiv.org/abs/2606.27154) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Benchmarking_Open-Weight_Found|Benchmarking Open-Weight Foundation Models for Global AI Technical Governance]] · [link](https://arxiv.org/abs/2606.26099) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Where_Do_CoT_Training_Gains_La|Where Do CoT Training Gains Land in LLM based Agents?]] · [link](https://arxiv.org/abs/2606.26935) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Investigating_LLMs_Problem_Sol|Investigating LLM's Problem Solving Capability -- a Study on Statics Questions]] · [link](https://arxiv.org/abs/2606.26103) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_When_Does_Combining_Language_M|When Does Combining Language Models Help? A Co-Failure Ceiling on Routing, Voting, and Mixture-of-Agents Across 67 Frontier Models]] · [link](https://arxiv.org/abs/2606.27288) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Ask_Dont_Judge_Binary_Question|Ask, Don't Judge: Binary Questions for Interpretable LLM Evaluation and Self-Improvement]] · [link](https://arxiv.org/abs/2606.27226) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Know2Guess_A_Contamination-Awa|Know2Guess: A Contamination-Aware Multi-Zone Benchmark for Knowledge-Boundary Evaluation in Large Language Models]] · [link](https://arxiv.org/abs/2606.26101) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Semantic_Early-Stopping_for_It|Semantic Early-Stopping for Iterative LLM Agent Loops]] · [link](https://arxiv.org/abs/2606.27009) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Diagnosing_Task_Insensitivity_|Diagnosing Task Insensitivity in Language Agents]] · [link](https://arxiv.org/abs/2606.26918) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_TOPS_First-Principles_Visual_T|TOPS: First-Principles Visual Token Pruning via Constructing Token Optimal Preservation Sets for Efficient MLLM Inference]] · [link](https://arxiv.org/abs/2606.27161) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Helpfulness_Hurts_Domain-Depen|Helpfulness Hurts: Domain-Dependent Degradation of Mid-Trained Compassion Values Under Post-Training]] · [link](https://arxiv.org/abs/2606.26102) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 27 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — Hạn chế và sai số tồn tại trong đánh giá và thực thi của LLM]]
- [[Radar — An toàn AI, Vượt rào và Khả năng Giải thích]]
- [[Radar — Nghiên cứu Hệ thống Đa đại lý & Môi trường Đánh giá (Multi-Agent Systems & Evalu]]
- [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình (chi tiết)]]
- [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình]]
- [[Radar — Đánh giá, Thử nghiệm Đỏ và Tính An toàn của Mô hình Lớn (chi tiết)]]