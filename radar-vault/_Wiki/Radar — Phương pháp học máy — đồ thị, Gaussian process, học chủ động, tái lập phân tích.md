---
aliases:
- học đồ thị
- Gaussian process
- học chủ động
- giảm chiều
- tái lập
- conformal
- độ bất định hồi quy
- sheaf
source_count: 15
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-15'
---

# Phương pháp học máy — đồ thị, Gaussian process, học chủ động, tái lập phân tích

> 🔬 Nghiên cứu · 15 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Đồ thị: cache biểu diễn cho dự đoán đường đi [[2026-12-01_radar_StrikeTwice_Reusable_Graph_Rep|nguồn]]; thực thể mới trong đồ thị tri thức theo thời gian [[2026-11-28_radar_From_Shared_Patterns_to_Indivi|nguồn]]; đánh giá huấn luyện bất biến cho suy luận thuật toán đồ thị [[2026-11-21_radar_Evaluating_invariance_training|nguồn]].
- Độ tin cậy số học và thống kê: độ chính xác double là ràng buộc ẩn khi tối ưu Gaussian process [[2026-11-27_radar_The_Danger_of_Double_Precision|nguồn]]; prior do LLM gợi ý chỉ có ích trong một số điều kiện [[2026-11-24_radar_When_Do_LLM-Elicited_Priors_He|nguồn]]; độ nhạy của giảm chiều [[2026-11-27_radar_A_Perturbation-Driven_Framewor|nguồn]].
- Dữ liệu không hoàn hảo: [[Radar — Hạ tầng AI và Cuộc đua chip bán dẫn|oracle]] từ chối [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|gán nhãn]] cũng mang thông tin [[2026-11-21_radar_Risk-optimal_active_learning_w|nguồn]]; thiếu phương thức sau triển khai [[2026-11-21_radar_Risk-Controlled_Correction_for|nguồn]]; tập thô mờ cho dữ liệu thiếu [[2026-11-27_radar_Conservative_Overlap_Fuzzy_Rou|nguồn]].
- Tái lập: có code chưa đủ, cần ghi lại chuỗi quyết định phân tích [[2026-11-27_radar_Code_availability_is_not_enoug|nguồn]]; chỉ số DISCO cho phân cụm theo mật độ [[2026-11-21_radar_Fast_and_Memory-Light_Evaluati|nguồn]]; INR học từ thô đến tinh [[2026-11-27_radar_ProPolar_Progressive_Polar_Dec|nguồn]].
- Độ [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|bất định]]: phân phối dự đoán hậu kiểm cho mô hình hồi quy đã triển khai (NLED) [[2026-12-03_radar_A_General_Framework_for_Post-H|nguồn]]; dự đoán bảo giới cho bộ phân loại thiếu phương thức [[2026-12-03_radar_Conformal_Prediction_with_Nest|nguồn]]; học từ điển sheaf cho tín hiệu mạng [[2026-12-03_radar_Sheaf_Dictionary_Learning_for_|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp học máy — đồ thị, Gaussian process, học chủ động, tái lập phân tích (chi tiết)|Phương pháp học máy — đồ thị, Gaussian process, học chủ động, tái lập phân tích — chi tiết]]

## Nguồn (15)
- [[2026-12-03_radar_A_General_Framework_for_Post-H|A General Framework for Post-Hoc Predictive Distributions on Fixed Regression Models via Local Error Distributions]] · [link](https://arxiv.org/abs/2612.02727) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Conformal_Prediction_with_Nest|Conformal Prediction with Nested Modality Masks]] · [link](https://arxiv.org/abs/2612.02928) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Sheaf_Dictionary_Learning_for_|Sheaf Dictionary Learning for Heterogeneous Network Signals]] · [link](https://arxiv.org/abs/2612.02783) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_StrikeTwice_Reusable_Graph_Rep|StrikeTwice: Reusable Graph Representations for Path Prediction]] · [link](https://arxiv.org/abs/2611.35308) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_From_Shared_Patterns_to_Indivi|From Shared Patterns to Individual Evidence: Two-Stage Reasoning for Emerging Entities in Temporal Knowledge Graphs]] · [link](https://arxiv.org/abs/2611.34708) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_The_Danger_of_Double_Precision|The Danger of Double Precision: Working Precision as a Hidden Constraint in Gaussian Process Maximum Likelihood]] · [link](https://arxiv.org/abs/2611.33647) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_ProPolar_Progressive_Polar_Dec|ProPolar: Progressive Polar Decomposition for Implicit Neural Representations]] · [link](https://arxiv.org/abs/2611.33567) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Conservative_Overlap_Fuzzy_Rou|Conservative Overlap Fuzzy Rough Sets for Incomplete Data]] · [link](https://arxiv.org/abs/2611.31329) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Code_availability_is_not_enoug|Code availability is not enough: schemas for documenting and extending data analysis]] · [link](https://arxiv.org/abs/2611.33167) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_A_Perturbation-Driven_Framewor|A Perturbation-Driven Framework for Sensitivity Analysis of Dimensionality Reduction]] · [link](https://arxiv.org/abs/2611.33523) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_When_Do_LLM-Elicited_Priors_He|When Do LLM-Elicited Priors Help? A Controlled Audit of Language Models as Priors for Small-Sample Bayesian Regression]] · [link](https://arxiv.org/abs/2611.27075) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Risk-optimal_active_learning_w|Risk-optimal active learning with informative abstention]] · [link](https://arxiv.org/abs/2611.24986) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Risk-Controlled_Correction_for|Risk-Controlled Correction for Frozen Multimodal Models under Missing Modalities]] · [link](https://arxiv.org/abs/2611.23886) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Fast_and_Memory-Light_Evaluati|Fast and Memory-Light Evaluation of Density-Based Clusterings with the DISCO Index in R]] · [link](https://arxiv.org/abs/2611.25114) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Evaluating_invariance_training|Evaluating invariance training with certified answer-changing controls in neural graph algorithms]] · [link](https://arxiv.org/abs/2611.23907) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phân tích toán học về khả năng phân loại Gaussian Mixture của mạng Leaky ReLU]]