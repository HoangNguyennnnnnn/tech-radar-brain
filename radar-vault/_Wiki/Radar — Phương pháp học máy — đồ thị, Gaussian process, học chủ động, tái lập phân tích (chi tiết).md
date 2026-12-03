---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-03
status: draft
source_count: 12
---

# Phương pháp học máy — đồ thị, Gaussian process, học chủ động, tái lập phân tích — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp học máy — đồ thị, Gaussian process, học chủ động, tái lập phân tích]] · 12 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

12 bài arXiv về các phương pháp học máy tổng quát.

- StrikeTwice: cache biểu diễn đồ thị (Edge-Vertex Transformer) để dự đoán thuộc tính đường đi, ứng dụng trong định tuyến mạng và sinh học. [[2026-12-01_radar_StrikeTwice_Reusable_Graph_Rep|nguồn]]
- Suy luận hai giai đoạn (mẫu chung → bằng chứng riêng) cho thực thể mới xuất hiện trong đồ thị tri thức theo thời gian. [[2026-11-28_radar_From_Shared_Patterns_to_Indivi|nguồn]]
- Nguy cơ của độ chính xác kép: độ chính xác tính toán là ràng buộc ẩn khi tối đa likelihood cho Gaussian process (ma trận hiệp phương sai thường điều kiện kém hơn mức double phân giải được). [[2026-11-27_radar_The_Danger_of_Double_Precision|nguồn]]
- ProPolar: phân rã cực tiến dần cho biểu diễn nơ-ron ngầm (INR), khớp với hành vi học từ thô đến tinh. [[2026-11-27_radar_ProPolar_Progressive_Polar_Dec|nguồn]]
- Tập thô mờ chồng lấn bảo thủ (COFRS) cho rút gọn thuộc tính trong hệ thông tin thiếu dữ liệu. [[2026-11-27_radar_Conservative_Overlap_Fuzzy_Rou|nguồn]]
- Có code là chưa đủ: schema để ghi lại và mở rộng chuỗi quyết định trong phân tích dữ liệu (từ làm sạch tới đặc tả mô hình) cùng lý do của từng bước. [[2026-11-27_radar_Code_availability_is_not_enoug|nguồn]]
- Khung phân tích độ nhạy dựa trên nhiễu cho các phương pháp giảm chiều: đo biểu diễn thấp chiều đổi bao nhiêu khi đầu vào biến động hợp lý. [[2026-11-27_radar_A_Perturbation-Driven_Framewor|nguồn]]
- Khi nào prior do LLM gợi ý có ích? Kiểm toán có kiểm soát việc dùng LLM đặt prior cho hồi quy Bayes mẫu nhỏ — benchmark thường dựng khớp với prior và mô hình có thể đã nhớ. [[2026-11-24_radar_When_Do_LLM-Elicited_Priors_He|nguồn]]
- Học chủ động tối ưu rủi ro khi oracle có thể từ chối trả nhãn — bản thân việc từ chối cũng mang thông tin cho bộ phân loại. [[2026-11-21_radar_Risk-optimal_active_learning_w|nguồn]]
- Hiệu chỉnh có kiểm soát rủi ro cho mô hình đa phương thức đã đóng băng khi bị thiếu phương thức sau triển khai. [[2026-11-21_radar_Risk-Controlled_Correction_for|nguồn]]
- Đánh giá phân cụm theo mật độ nhanh, nhẹ bộ nhớ bằng chỉ số DISCO (gói discoCVI cho R), chấm cả chất lượng nhãn nhiễu. [[2026-11-21_radar_Fast_and_Memory-Light_Evaluati|nguồn]]
- Đánh giá huấn luyện bất biến cho bộ suy luận thuật toán đồ thị bằng đối chứng 'đổi đáp án' có chứng nhận — xem mô hình có mất độ nhạy với thay đổi quan trọng không. [[2026-11-21_radar_Evaluating_invariance_training|nguồn]]

## Nguồn (12)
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
