---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["Taylor Importance", "Accuracy Prediction", "Early Training Metrics", "Neural Architecture Search", "NAS-Bench-201"]
updated: 2026-12-15
status: draft
source_count: 1
---

# Dự đoán độ chính xác mô hình sớm qua chỉ số Taylor Importance

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- Đo lường chỉ số "Taylor importance dựa trên kích hoạt" trong 3 epoch huấn luyện đầu tiên để dự đoán độ chính xác cuối cùng của mạng nơ-ron.
- Chỉ số ước tính sự thay đổi của hàm tổn thất nếu loại bỏ từng kích hoạt riêng lẻ trong một lớp và tính trung bình trên lớp đó.
- Trên NAS-Bench-201, bổ sung Taylor vào các bộ dự đoán giúp giảm từ 23.7% đến 26.6% sai số tuyệt đối trung bình (MAE) khi dự đoán mô hình tốt nhất.
- Đo đạc chỉ số này chỉ tốn 0.49 giây nhưng giúp tiết kiệm hàng trăm giờ GPU phải huấn luyện thử các kiến trúc kém.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Dự đoán độ chính xác mô hình sớm qua chỉ số Taylor Importance (chi tiết)|Dự đoán độ chính xác mô hình sớm qua chỉ số Taylor Importance — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Predicting_Neural_Network_Accu|Predicting Neural Network Accuracy from Early Training: Activation-Based Taylor Importance and Input Redundancy]] · [link](https://arxiv.org/abs/2612.17505) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
