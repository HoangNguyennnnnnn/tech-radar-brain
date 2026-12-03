---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-03
status: draft
source_count: 8
---

# Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic]] · 8 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

8 bài arXiv về tối ưu hoá, lập kế hoạch và vai trò của LLM trong đó.

- EvoScore: tìm kiếm chương trình tiến hoá có LLM dẫn đường để sinh heuristic xếp hình chữ nhật 2D trực tuyến. [[2026-12-01_radar_EvoScore_LLM-Guided_Evolutiona|nguồn]]
- Hồi sinh CuDPlan — bộ lập kế hoạch cổ điển tối ưu chi phí chạy trên GPU — sau thời gian dài không biên dịch được trên phần cứng mới, và mở rộng thêm. [[2026-12-01_radar_After_15_Years_of_a_Sleeping_B|nguồn]]
- Mô hình quyết định đa dụng dẫn đường tinh chỉnh cấu hình hệ AI với ngân sách hạn chế. [[2026-11-28_radar_General-Purpose_Decision_Model|nguồn]]
- Các mẫu lỗi khi LLM mô hình hoá bài toán tối ưu công nghiệp từ ngôn ngữ tự nhiên — hay sinh mô hình không chạy được hoặc sai ràng buộc. [[2026-11-27_radar_Understanding_Failure_Patterns|nguồn]]
- I-PRP: tinh chỉnh sau ủ cho tối ưu tổ hợp, khai thác cả quần thể lời giải của annealer song song thay vì chỉ tinh chỉnh lời giải tốt nhất. [[2026-11-27_radar_Dont_Waste_the_Population_Post|nguồn]]
- Scone: tối ưu tổ hợp bằng mạng nơ-ron nhận biết đối xứng cho bài toán tô màu đồ thị (NP-khó). [[2026-11-21_radar_Scone_Symmetry-aware_Neural_Co|nguồn]]
- Học với lớp MCMC tìm kiếm cục bộ — tích hợp lớp tối ưu tổ hợp vào mạng nơ-ron có bảo đảm lý thuyết kể cả khi solver không chính xác. [[2026-11-21_radar_Learning_with_Local_Search_MCM|nguồn]]
- HapBO: tối ưu Bayes khai thác prior chuyên gia diễn đạt bằng ngôn ngữ tự nhiên (trực giác, tài liệu) thay vì phân phối toán học. [[2026-11-21_radar_HapBO_Harnessed_alpha-pi_Bayes|nguồn]]

## Nguồn (8)
- [[2026-12-01_radar_EvoScore_LLM-Guided_Evolutiona|EvoScore: LLM-Guided Evolutionary Program Search for Online Two-Dimensional Strip-Packing Heuristics]] · [link](https://arxiv.org/abs/2611.35655) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_After_15_Years_of_a_Sleeping_B|After 15 Years of a Sleeping Beauty: Revitalizing and Extending the GPU Planner]] · [link](https://arxiv.org/abs/2611.35069) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_General-Purpose_Decision_Model|General-Purpose Decision Models for AI Configuration Tuning]] · [link](https://arxiv.org/abs/2611.33190) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Understanding_Failure_Patterns|Understanding Failure Patterns in LLM-Based Mathematical Optimization Modeling]] · [link](https://arxiv.org/abs/2611.33351) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Dont_Waste_the_Population_Post|Don't Waste the Population: Post-Anneal Refinement for Combinatorial Optimization]] · [link](https://arxiv.org/abs/2611.33766) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Scone_Symmetry-aware_Neural_Co|Scone: Symmetry-aware Neural Combinatorial Optimization for Graph Coloring]] · [link](https://arxiv.org/abs/2611.25273) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Learning_with_Local_Search_MCM|Learning with Local Search MCMC Layers]] · [link](https://arxiv.org/abs/2505.14240) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_HapBO_Harnessed_alpha-pi_Bayes|HapBO: Harnessed $\alpha$-$\pi$ Bayesian Optimization via Expert Natural Language Priors]] · [link](https://arxiv.org/abs/2611.25100) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
