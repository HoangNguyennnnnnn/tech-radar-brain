---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Pull Request Merge Prediction
- LLM Test Reliability
- Static IPC Estimation
- Assembly-Supervised Learning
- LightGBM
- CodeBERT
updated: '2026-12-27'
status: draft
source_count: 3
---

# Đánh giá chất lượng và hiệu năng mã nguồn do AI Coding Agent tạo ra

> 🔬 Nghiên cứu · 3 nguồn · 🗓 🆕 Mới 2026-12-23

## Điểm chính

- Mô hình LightGBM dự đoán khả năng chấp nhận (merge) các Pull Request (PR) do agent tạo ra đạt AUC 0.84 trên tập dữ liệu 65.745 PR.
- Phản hồi thất bại từ các bài kiểm thử do LLM tự sinh (test-fail feedback) có độ tin cậy rất thấp; phần lớn bài test lỗi bản thân nó đã viết sai chứ không phải do mã nguồn sai.
- Mô hình giám sát qua mã hợp ngữ (assembly-supervised learning) giúp ước tính chỉ số IPC (Instructions Per Cycle) từ mã nguồn C chưa biên dịch, nâng hệ số $R^2$ từ 0,593 lên 0,759.
- Mô hình dự đoán PR giảm hiệu năng rõ rệt khi áp dụng cho các kho mã nguồn hoặc agent lập trình chưa từng xuất hiện trong tập huấn luyện.
- Sử dụng phản hồi test-fail không tin cậy để tinh chỉnh mã nguồn (refinement) dẫn đến kết quả cải thiện kém hơn so với phản hồi tin cậy.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Đánh giá chất lượng và hiệu năng mã nguồn do AI Coding Agent tạo ra (chi tiết)|Đánh giá chất lượng và hiệu năng mã nguồn do AI Coding Agent tạo ra — chi tiết]]

## Nguồn (3)
- [[2026-12-23_radar_The_Road_to_Merge_Factors_and_|The Road to Merge: Factors and Early Predictors of Acceptance for Agent-Authored Pull Requests]] · [link](https://arxiv.org/abs/2612.32253) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_The_Reliability_of_Test-Execut|The Reliability of Test-Execution Feedback from LLM-Generated Tests in Code Refinement]] · [link](https://arxiv.org/abs/2612.33596) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Source-Level_Static_Performanc|Source-Level Static Performance Estimation Through Assembly-Supervised Learning]] · [link](https://arxiv.org/abs/2612.34470) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khả năng lựa chọn mã nguồn của bộ đánh giá độ chính xác học máy]]
- [[Radar — Giao thức git-signoff xác thực trách nhiệm người lập trình]]
- [[Radar — Nghiên cứu AI- Hệ thống Agent, lập kế hoạch và chất lượng mã nguồn]]
- [[Radar — Kiểm thử Tự động cho Đánh giá Bài báo Khoa học và Sinh Mã nguồn]]
- [[Radar — Chất lượng code do AI agent viết — review, độ phức tạp, lỗi lan truyền]]