---
aliases:
- Graph-Constrained Path Prediction
- Route Choice
- Feasibility
- Masked Decoding
- Logit Supervision
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-12
---

# Phân tách dự đoán đường đi và tính khả thi trong đồ thị constrained

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- Nghiên cứu thiết kế che (masking) các nút không khả thi trong bài toán dự đoán đường đi trên đồ thị (như mạng lưới [[Radar — Nghiên cứu AI- Ứng dụng Khoa học, Năng lượng & Giao thông|giao thông]]).
- Chỉ ra rằng việc che các nút không khả thi trong quá trình huấn luyện loại bỏ giám sát trực tiếp trên logit của các nút bị trừ ra.
- Mô hình huấn luyện có che (masked-trained) sẽ gán điểm cao nhất cho các nút không khả thi nếu gỡ bỏ bộ lọc mask lúc decode.
- Các mô hình huấn luyện trên toàn bộ từ vựng (full-vocabulary) duy trì tính khả thi và độ chính xác tốt hơn khi không có mask.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phân tách dự đoán đường đi và tính khả thi trong đồ thị constrained (chi tiết)|Phân tách dự đoán đường đi và tính khả thi trong đồ thị constrained — chi tiết]]

## Nguồn (1)
- [[2026-12-10_radar_Separating_Route_Choice_from_F|Separating Route Choice from Feasibility in Graph-Constrained Path Prediction]] · [link](https://arxiv.org/abs/2612.14134) · 📅 Thu, 10 Dec 2026 00:00:00 -0500