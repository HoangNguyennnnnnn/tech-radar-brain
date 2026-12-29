---
aliases:
- RLVR
- reward model
- LLM judge
- suy luận tiềm ẩn
- post-training
- MoE
- siêu tham số RL
- DPO
- suy luận toán
source_count: 16
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-20'
---

# Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn

> 🔬 Nghiên cứu · 16 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Giám khảo và phần thưởng: RL thừa hưởng điểm mù của LLM judge chứ không phải tri thức của nó (814 lần chạy RL) [[2026-11-21_radar_Blind_Spots_Travel_Knowledge_S|nguồn]]; phần thưởng đã hiệu chỉnh xác suất (RLCDR) [[2026-11-21_radar_Calibrated_Decision_Rewards_Tr|nguồn]]; tái token hoá làm lệch cập nhật [[Radar — Tiến bộ trong Chẩn đoán, Giám sát và Kiểm soát AI Agent|RLVR]] [[2026-11-24_radar_How_Far_Does_Lossless_Re-token|nguồn]].
- Tác dụng phụ: LLM ghi nhớ chính ảo giác của mình khi áp công thức huấn luyện thiên suy luận sang miền khác [[2026-11-24_radar_LLMs_Memorize_Their_Own_Halluc|nguồn]]; RL vẫn 'gỡ học' được dữ liệu SFT bị hỏng nặng [[2026-11-24_radar_Reinforcement_Learning_Unlearn|nguồn]].
- Bài khó và văn bản dài: sinh vết suy luận thay thế đa dạng (DART) [[2026-11-28_radar_Diverse_Alternative_Reasoning_|nguồn]]; giám sát quá trình tầm ngắn cho văn bản dài [[2026-11-24_radar_Breaking_the_Long_Horizon_Shor|nguồn]]; học tóm tắt để kéo dài suy luận [[2026-11-27_radar_Self-Improving_Long-Horizon_Re|nguồn]].
- Hiệu quả và đa phương thức: suy luận bằng ít token hơn [[2026-11-24_radar_Reasoning_in_Fewer_Tokens_Conc|nguồn]]; ngẫu nhiên động cho suy luận tiềm ẩn (DLaR) [[2026-11-28_radar_DLaR_Dynamic_Stochasticity_Con|nguồn]]; gán tín dụng thị giác (ViCARD) [[2026-11-27_radar_ViCARD_Visual_Credit_Assignmen|nguồn]]; phân bổ giám sát thị giác (VisAlloc) [[2026-11-21_radar_VisAlloc_Allocating_Visual_Sup|nguồn]].
- Bất ổn khi RL trên MoE: chẩn đoán chính xác từng bit sự lệch huấn luyện–suy luận ở 3 họ mô hình [[2026-12-03_radar_Beyond_Routing_Flips_Asymmetri|nguồn]]; chuyển siêu tham số RL từ [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|mô hình nhỏ]] sang lớn [[2026-12-03_radar_Hyperparameter_Transfer_For_Re|nguồn]].
- [[Radar — Căn chỉnh và an toàn mô hình — giám sát, reward hacking, chuẩn mực văn hoá|DPO]] và suy luận toán: tách tác động của thuật toán và dữ liệu ưu tiên trên [[Radar — Dấu vết ngầm mang ý nghĩa thuộc tính trong mô hình ngôn ngữ lớn|Llama-3.2]]-3B [[2026-12-03_radar_When_Does_Preference_Optimizat|nguồn]]; nhắc tự kiểm tra ở bước dễ sai dựa trên kinh nghiệm sửa lỗi [[2026-12-03_radar_Guide_as_You_Go_Experience-Dri|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn (chi tiết)|Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn — chi tiết]]

## Nguồn (16)
- [[2026-12-03_radar_Beyond_Routing_Flips_Asymmetri|Beyond Routing Flips: Asymmetric Silencing, Phase Bifurcation, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.02954) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Hyperparameter_Transfer_For_Re|Hyperparameter Transfer For Reinforcement Learning Post-Training]] · [link](https://arxiv.org/abs/2612.02728) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_When_Does_Preference_Optimizat|When Does Preference Optimization Transfer to Reasoning? A Preference-Signal Ablation on Llama-3.2-3B-Instruct]] · [link](https://arxiv.org/abs/2612.03912) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Guide_as_You_Go_Experience-Dri|Guide as You Go: Experience-Driven Streaming Guidance for Mathematical Reasoning]] · [link](https://arxiv.org/abs/2612.02997) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_Diverse_Alternative_Reasoning_|Diverse Alternative Reasoning Traces for Hard Math Problems]] · [link](https://arxiv.org/abs/2611.34928) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_DLaR_Dynamic_Stochasticity_Con|DLaR: Dynamic Stochasticity Control for Latent Reasoning in Large Language Models]] · [link](https://arxiv.org/abs/2611.33962) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_ViCARD_Visual_Credit_Assignmen|ViCARD: Visual Credit Assignment with Reward-Gated Distillation for Multimodal Reasoning]] · [link](https://arxiv.org/abs/2611.33437) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Self-Improving_Long-Horizon_Re|Self-Improving Long-Horizon Reasoning by Learning Summaries from Local Continuations]] · [link](https://arxiv.org/abs/2611.31621) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Reinforcement_Learning_Unlearn|Reinforcement Learning Unlearns Corrupted SFT Reasoning]] · [link](https://arxiv.org/abs/2611.26756) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Reasoning_in_Fewer_Tokens_Conc|Reasoning in Fewer Tokens: Concept-Normalized Multilingual Scratchpads and Reversible Model-Adaptive Reasoning Codes]] · [link](https://arxiv.org/abs/2611.27326) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_LLMs_Memorize_Their_Own_Halluc|LLMs Memorize Their Own Hallucinations During Post-Training]] · [link](https://arxiv.org/abs/2611.26863) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_How_Far_Does_Lossless_Re-token|How Far Does Lossless Re-tokenization Move an RLVR Update?]] · [link](https://arxiv.org/abs/2611.27083) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Breaking_the_Long_Horizon_Shor|Breaking the Long Horizon: Short-Horizon Process Supervision for Long-Form Generation in LLMs]] · [link](https://arxiv.org/abs/2611.27348) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_VisAlloc_Allocating_Visual_Sup|VisAlloc: Allocating Visual Supervision for On-Policy Self-Distillation]] · [link](https://arxiv.org/abs/2611.25069) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Calibrated_Decision_Rewards_Tr|Calibrated Decision Rewards: Training Language Models with a Judge That Knows How Sure It Is]] · [link](https://arxiv.org/abs/2611.25135) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Blind_Spots_Travel_Knowledge_S|Blind Spots Travel, Knowledge Stays Home: What RL Inherits from an LLM Judge]] · [link](https://arxiv.org/abs/2611.25191) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tiêu chuẩn hóa đánh giá và cải tiến quy trình tinh chỉnh học tăng cường cho LLM]]
- [[Radar — Tối ưu suy luận, tự điều chỉnh và quản lý độ bất định của LLM]]
- [[Radar — Hạn chế và sai số tồn tại trong đánh giá và thực thi của LLM]]