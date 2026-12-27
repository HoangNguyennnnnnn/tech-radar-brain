---
type: note
aliases:
- Neural ODEs
- Knowledge Distillation
- Signed Graph Learning
- EEG Workload
- MRI Pfirrmann Grade
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-27'
---

# Xử lý tín hiệu sinh học và y tế bằng học máy

> 🔬 Nghiên cứu · 4 nguồn · 🗓 🆕 Mới 2026-12-10

## Điểm chính

- Mô hình Neural ODEs kết hợp chưng cất trí thức (Knowledge Distillation) cải thiện hiệu năng dự báo chuỗi thời gian y tế so với LSTM.
- Thuật toán phương trình vi phân thường (ODE) vượt trội hơn LSTM từ 44,86% đến 95,27% ở các chỉ số sai số SMAPE, MAE và MSE khi dự báo ca nhiễm COVID-19.
- Mạng đồ thị ký hiệu gần cân bằng (Near-Balanced Signed Graph) giúp giảm hơn 95% tham số so với SOTA trong dự báo điểm trầm cảm qua [[Radar — Giải mã não và ngôn ngữ — MEG, EEG, fMRI|fMRI]].
- Khung mẫu mờ phân lớp [[Radar — Giải mã não và ngôn ngữ — MEG, EEG, fMRI|EEG]] cải thiện khả năng phân loại tải công việc trí óc khi chuyển đổi giữa các đối tượng và phiên đo.
- Mô hình cộng tính liên tục đạt chỉ số Kappa 0,870 trong đánh giá thoái hóa đĩa đệm cột sống thắt lưng trên ảnh [[Radar — AI đọc ảnh CT, MRI, siêu âm — tổn thương nhỏ, ca cấp cứu, tái tạo ảnh|MRI]] T2.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Xử lý tín hiệu sinh học và y tế bằng học máy (chi tiết)|Xử lý tín hiệu sinh học và y tế bằng học máy — chi tiết]]

## Nguồn (4)
- [[2026-12-10_radar_Knowledge_distillation_on_regr|Knowledge distillation on regression tasks for healthcare time series using neural ordinary differential equations]] · [link](https://arxiv.org/abs/2612.14033) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Near-Balanced_Signed_Graph_Lea|Near-Balanced Signed Graph Learning & Filtering for Depression Score Prediction]] · [link](https://arxiv.org/abs/2612.14406) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Class-Aware_Fuzzy_Prototype-Ba|Class-Aware Fuzzy Prototype-Based EEG Workload Classification with Cross-Subject and Cross-Session Generalization]] · [link](https://arxiv.org/abs/2612.14632) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Continuous_Quantification_of_I|Continuous Quantification of Intervertebral Disc Degeneration on T2-Weighted MRI Using Interpretable Additive Models]] · [link](https://arxiv.org/abs/2612.13762) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — DeepIMC- Mô hình hóa và hiệu chỉnh nhanh dự báo dịch bệnh bằng Machine Learning]]
- [[Radar — Ứng dụng phát hiện OOD bảo vệ mô hình dự đoán rủi ro té ngã ADFICE_IT]]
- [[Radar — Giao diện não - máy tính và mô hình sinh học]]