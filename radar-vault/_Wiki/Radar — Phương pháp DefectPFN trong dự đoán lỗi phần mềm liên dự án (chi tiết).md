---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-29
status: draft
source_count: 1
---

# Phương pháp DefectPFN trong dự đoán lỗi phần mềm liên dự án — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp DefectPFN trong dự đoán lỗi phần mềm liên dự án]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Dự đoán lỗi phần mềm liên dự án (Cross-Project Defect Prediction) là một thách thức lớn khi dự án mục tiêu thiếu hụt dữ liệu nhãn và có sự chênh lệch lớn về phân phối chỉ số phần mềm. Bài báo (arXiv:2612.32068v1) đề xuất DefectPFN – một khung làm việc dựa trên phương pháp Prior-Fitted Network giúp dự đoán lỗi mà không cần cập nhật tham số riêng cho dự án mục tiêu trong quá trình suy luận.

DefectPFN kết hợp mã hóa chỉ số ngữ nghĩa, chọn lọc dự án nguồn dựa trên độ tương thích, biểu diễn dự phòng học được và cơ chế cross-attention. Đánh giá thực nghiệm trên 31 dự án thuộc các tập dữ liệu AEEEM, JIRA và ReLink so sánh với Random Forest, XGBoost và TabPFN. Kết quả cho thấy DefectPFN đạt độ chính xác cân bằng cao hơn hẳn TabPFN trên AEEEM và JIRA, đồng thời xác lập đỉnh hiệu năng về F1, Average Precision và ROC-AUC trên ReLink. Nghiên cứu cũng chỉ ra việc lựa chọn dự án nguồn đơn lẻ đạt hiệu quả cao hơn gom nhóm đa nguồn.

---

## Nguồn (1)
- [[2026-12-23_radar_DefectPFN_Prior-Fitted_Context|DefectPFN: Prior-Fitted Contextual Learning for Heterogeneous Software Defect Prediction]] · [link](https://arxiv.org/abs/2612.32068) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
