---
aliases:
- tối ưu tổ hợp
- tối ưu Bayes
- lập kế hoạch
- heuristic
- mô hình hoá tối ưu
- EpicCO
- SAT
- tối ưu Bayes đa mục tiêu
- mô hình tối ưu
source_count: 14
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-12'
---

# Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic

> 🔬 Nghiên cứu · 14 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- LLM trong tối ưu hoá: sinh heuristic xếp hình bằng tìm kiếm tiến hoá (EvoScore) [[2026-12-01_radar_EvoScore_LLM-Guided_Evolutiona|nguồn]]; prior chuyên gia bằng ngôn ngữ tự nhiên cho tối ưu Bayes (HapBO) [[2026-11-21_radar_HapBO_Harnessed_alpha-pi_Bayes|nguồn]]; các mẫu lỗi khi LLM mô hình hoá bài toán tối ưu công nghiệp [[2026-11-27_radar_Understanding_Failure_Patterns|nguồn]].
- Tối ưu tổ hợp: tinh chỉnh cả quần thể lời giải của annealer (I-PRP) [[2026-11-27_radar_Dont_Waste_the_Population_Post|nguồn]]; tô màu đồ thị nhận biết đối xứng (Scone) [[2026-11-21_radar_Scone_Symmetry-aware_Neural_Co|nguồn]]; lớp [[Radar — Phương pháp lấy mẫu SPIFFY-MCMC cho mô hình xác suất phức tạp|MCMC]] tìm kiếm cục bộ trong mạng nơ-ron [[2026-11-21_radar_Learning_with_Local_Search_MCM|nguồn]].
- Hồi sinh bộ [[Radar — Nghiên cứu AI- Hệ thống Agent, lập kế hoạch và chất lượng mã nguồn|lập kế hoạch]] cổ điển trên GPU (CuDPlan) [[2026-12-01_radar_After_15_Years_of_a_Sleeping_B|nguồn]]; tinh chỉnh cấu hình hệ AI [[2026-11-28_radar_General-Purpose_Decision_Model|nguồn]].
- Agent LLM cải tiến bộ giải tối ưu tổ hợp hàng đầu (EpicCO) [[2026-12-03_radar_EpicCO_Evolving_Frontier_Solve|nguồn]]; kiểm chứng nơ-ron–ký hiệu khi LLM dịch bài toán thực tế thành mô hình tối ưu [[2026-12-03_radar_Neuro-Symbolic_Verification_an|nguồn]].
- Nền tảng: bộ giải SAT dựa trên gradient [[2026-12-03_radar_On_the_fundamentals_of_gradien|nguồn]]; thiết kế thí nghiệm Bayes trên đồ thị tìm kiếm [[2026-12-03_radar_Certify_the_decision_not_the_o|nguồn]]; tối ưu Bayes đa mục tiêu (OPL) [[2026-12-03_radar_Optimistic_Predicate_Logic_Ret|nguồn]]; học giải bất đẳng thức biến phân cho cân bằng nhiều bên [[2026-12-03_radar_Learning_to_Solve_Non-Potentia|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic (chi tiết)|Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic — chi tiết]]

## Nguồn (14)
- [[2026-12-03_radar_EpicCO_Evolving_Frontier_Solve|EpicCO: Evolving Frontier Solvers for Combinatorial Optimization with LLM Agents]] · [link](https://arxiv.org/abs/2612.02477) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Certify_the_decision_not_the_o|Certify the decision, not the outcome: Bayesian experimental design on search graphs]] · [link](https://arxiv.org/abs/2612.02877) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Optimistic_Predicate_Logic_Ret|Optimistic Predicate Logic: Rethinking Multi-Objective Bayesian Optimization]] · [link](https://arxiv.org/abs/2612.02926) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_On_the_fundamentals_of_gradien|On the fundamentals of gradient-based SAT solvers]] · [link](https://arxiv.org/abs/2612.02804) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Learning_to_Solve_Non-Potentia|Learning to Solve Non-Potential Variational Inequalities with Amortized Extragradient]] · [link](https://arxiv.org/abs/2612.02714) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Neuro-Symbolic_Verification_an|Neuro-Symbolic Verification and Refinement for LLM-Based Optimisation Modelling]] · [link](https://arxiv.org/abs/2612.02965) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_EvoScore_LLM-Guided_Evolutiona|EvoScore: LLM-Guided Evolutionary Program Search for Online Two-Dimensional Strip-Packing Heuristics]] · [link](https://arxiv.org/abs/2611.35655) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_After_15_Years_of_a_Sleeping_B|After 15 Years of a Sleeping Beauty: Revitalizing and Extending the GPU Planner]] · [link](https://arxiv.org/abs/2611.35069) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_General-Purpose_Decision_Model|General-Purpose Decision Models for AI Configuration Tuning]] · [link](https://arxiv.org/abs/2611.33190) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Understanding_Failure_Patterns|Understanding Failure Patterns in LLM-Based Mathematical Optimization Modeling]] · [link](https://arxiv.org/abs/2611.33351) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Dont_Waste_the_Population_Post|Don't Waste the Population: Post-Anneal Refinement for Combinatorial Optimization]] · [link](https://arxiv.org/abs/2611.33766) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Scone_Symmetry-aware_Neural_Co|Scone: Symmetry-aware Neural Combinatorial Optimization for Graph Coloring]] · [link](https://arxiv.org/abs/2611.25273) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Learning_with_Local_Search_MCM|Learning with Local Search MCMC Layers]] · [link](https://arxiv.org/abs/2505.14240) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_HapBO_Harnessed_alpha-pi_Bayes|HapBO: Harnessed $\alpha$-$\pi$ Bayesian Optimization via Expert Natural Language Priors]] · [link](https://arxiv.org/abs/2611.25100) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tinh chỉnh LLM quy mô lớn bằng Chiến lược Tiến hóa (ES)]]