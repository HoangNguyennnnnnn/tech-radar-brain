---
source_count: 14
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-12-12'
---

# Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic]] · 14 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

8 bài arXiv về tối ưu hoá, lập kế hoạch và vai trò của LLM trong đó.

- EvoScore: tìm kiếm chương trình tiến hoá có LLM dẫn đường để sinh [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|heuristic]] xếp hình chữ nhật 2D trực tuyến. [[2026-12-01_radar_EvoScore_LLM-Guided_Evolutiona|nguồn]]
- Hồi sinh CuDPlan — bộ lập kế hoạch cổ điển tối ưu chi phí chạy trên GPU — sau thời gian dài không biên dịch được trên phần cứng mới, và mở rộng thêm. [[2026-12-01_radar_After_15_Years_of_a_Sleeping_B|nguồn]]
- Mô hình quyết định đa dụng dẫn đường tinh chỉnh cấu hình hệ AI với ngân sách hạn chế. [[2026-11-28_radar_General-Purpose_Decision_Model|nguồn]]
- Các mẫu lỗi khi LLM mô hình hoá bài toán tối ưu công nghiệp từ ngôn ngữ tự nhiên — hay sinh mô hình không chạy được hoặc sai ràng buộc. [[2026-11-27_radar_Understanding_Failure_Patterns|nguồn]]
- I-PRP: tinh chỉnh sau ủ cho [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|tối ưu tổ hợp]], khai thác cả quần thể lời giải của annealer song song thay vì chỉ tinh chỉnh lời giải tốt nhất. [[2026-11-27_radar_Dont_Waste_the_Population_Post|nguồn]]
- Scone: [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|tối ưu tổ hợp]] bằng mạng nơ-ron nhận biết đối xứng cho bài toán tô màu đồ thị (NP-khó). [[2026-11-21_radar_Scone_Symmetry-aware_Neural_Co|nguồn]]
- Học với lớp [[Radar — Phương pháp lấy mẫu SPIFFY-MCMC cho mô hình xác suất phức tạp|MCMC]] tìm kiếm cục bộ — tích hợp lớp [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|tối ưu tổ hợp]] vào mạng nơ-ron có bảo đảm lý thuyết kể cả khi solver không chính xác. [[2026-11-21_radar_Learning_with_Local_Search_MCM|nguồn]]
- HapBO: [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|tối ưu Bayes]] khai thác prior chuyên gia diễn đạt bằng ngôn ngữ tự nhiên (trực giác, tài liệu) thay vì phân phối toán học. [[2026-11-21_radar_HapBO_Harnessed_alpha-pi_Bayes|nguồn]]

**🔄 Bổ sung 2026-12-04:**
6 bài arXiv (3/12) về [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|tối ưu tổ hợp]], [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|tối ưu Bayes]] và cân bằng.

- [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|EpicCO]]: agent LLM cải tiến các bộ giải [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|tối ưu tổ hợp]] hàng đầu, không chỉ sửa hàm lẻ trong bộ giải đơn giản [[2026-12-03_radar_EpicCO_Evolving_Frontier_Solve|nguồn]]
- Thiết kế thí nghiệm Bayes trên đồ thị tìm kiếm: chứng nhận hành động đầu tiên là tối ưu mà không cần biết hết các bước tiếp theo [[2026-12-03_radar_Certify_the_decision_not_the_o|nguồn]]
- Logic vị từ lạc quan (OPL) cho [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|tối ưu Bayes đa mục tiêu]] khi các mục tiêu được đánh giá đồng thời ở những điểm khác nhau [[2026-12-03_radar_Optimistic_Predicate_Logic_Ret|nguồn]]
- Phân tích nền tảng của bộ giải [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|SAT]] dựa trên gradient: tương tác giữa quá trình tối ưu, cấu trúc bài toán, phép biến đổi công thức và mạng nơ-ron [[2026-12-03_radar_On_the_fundamentals_of_gradien|nguồn]]
- Học cách giải bất đẳng thức biến phân không thế năng (cân bằng nhiều bên trong thị trường năng lượng, đấu giá, [[Radar — Nghiên cứu AI- Ứng dụng Khoa học, Năng lượng & Giao thông|giao thông]]) bằng extragradient khấu hao, thay vì giải lại mỗi khi đổi tham số [[2026-12-03_radar_Learning_to_Solve_Non-Potentia|nguồn]]
- Kiểm chứng và tinh chỉnh kết hợp nơ-ron–ký hiệu khi LLM dịch bài toán thực tế thành mô hình tối ưu, vì kiểm tra cả mô hình bằng tay rất khó [[2026-12-03_radar_Neuro-Symbolic_Verification_an|nguồn]]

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