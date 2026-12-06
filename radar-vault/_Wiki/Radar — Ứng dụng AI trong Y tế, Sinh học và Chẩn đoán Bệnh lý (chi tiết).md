---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-12-04'
---

# Ứng dụng AI trong Y tế, Sinh học và Chẩn đoán Bệnh lý — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng AI trong Y tế, Sinh học và Chẩn đoán Bệnh lý]] · 3 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Nghiên cứu về cảnh báo sự cố y tế đã phát triển thuật toán cảnh báo ngã sớm trước nhiều giây cho bệnh nhân mắc bệnh Parkinson dựa trên cảm biến động học (IMU) gắn ở giày và [[Radar — AI chẩn đoán qua ảnh bệnh học, mắt, răng, tim và tiêu bản máu|điện tâm đồ]] ([[Radar — AI chẩn đoán qua ảnh bệnh học, mắt, răng, tim và tiêu bản máu|ECG]]) đeo ở ngực. Bằng cách trích xuất [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] từ hai [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|mô hình nền]] tảng NormWear và ECGFounder, hệ thống đạt AUROC 0.748 ở mốc dự báo trước 25 giây (dựa trên IMU) và AUROC 0.725 ở mốc 5 giây (nhờ sự kết hợp bổ trợ dữ liệu ECG tự chủ).

Trong sinh học tính toán, kỹ thuật Permuted Evolutionary Tuning áp dụng mục tiêu giải mã chuỗi đồng dạng bị đảo trật tự để tinh chỉnh mô hình protein ProtT5. Kết quả cho thấy mô hình nâng hệ số tương quan Spearman trong dự đoán hiệu ứng biến thể đơn (substitutions) từ 0.397 lên 0.432 (vượt qua mô hình ESM2 là 0.414). Đột phá lớn nhất nằm ở khả năng dự đoán các đột biến thêm/bớt axit amin (indels), tăng chỉ số từ 0.215 lên 0.491.

Trong mảng AI y tế đa phương thức, mô hình InfiMed2 giải quyết hạn chế thiếu giải thích chuyên môn của các tập VQA ngắn. Được huấn luyện trên ngữ liệu 55B token chuyên ngành kết hợp chiến lược tạo câu trả lời giải thích có kiểm soát độ ổn định, InfiMed2-4B đạt 66.73% chính xác sau RLVR (vượt Qwen3.5-9B), trong khi phiên bản InfiMed2-27B thiết lập kỷ lục mới với 73.72% độ chính xác trung bình trên 5 bộ benchmark y khoa.

---

## Nguồn (3)
- [[2026-12-04_radar_Predicting_falls_and_near_fall|Predicting falls and near falls with wearable IMU and ECG in parkinson]] · [link](https://arxiv.org/abs/2612.03135) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Permuted_Evolutionary_Tuning_I|Permuted Evolutionary Tuning Improves Protein Language Modeling for Variant Effect Prediction]] · [link](https://arxiv.org/abs/2612.04304) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_InfiMed2_Medical_MLLMs_from_He|InfiMed2: Medical MLLMs from Heterogeneous Evidence and Stability-Aware Explanatory Supervision]] · [link](https://arxiv.org/abs/2609.34798) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Ứng dụng AI trong Y tế và Sức khỏe Tâm thần]]
- [[Radar — Ứng dụng AI trong Y tế, Tín hiệu Sinh học & Tâm thần học]]