---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Post-Training Quantization
- PTQ
- Calibration Error
- Lower Bounds
- Group Scaling
updated: '2026-12-27'
status: draft
source_count: 1
---

# Chặn hạ cho lỗi hiệu chỉnh lượng hóa trọng số mạng nơ-ron sau huấn luyện

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Thiết lập chặn hạ (lower bounds) lý thuyết cho lỗi hiệu chỉnh lớp (layerwise calibration error) trong lượng hóa PTQ.
- Phân tích sự phụ thuộc của chặn hạ vào: độ rộng bit lượng hóa (bit-width), số lượng và cấu trúc tham số phụ trợ, và hình học của dữ liệu hiệu chỉnh.
- Xem xét các trường hợp: group scaling, per-channel scaling, low-rank scaling và hiệu chỉnh low-rank cộng dồn.
- Cung cấp cơ sở toán học giúp các kỹ sư thiết kế đánh giá chính xác sự đổi trác (trade-off) khi thêm các tham số phụ trợ vào thuật toán PTQ.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Chặn hạ cho lỗi hiệu chỉnh lượng hóa trọng số mạng nơ-ron sau huấn luyện (chi tiết)|Chặn hạ cho lỗi hiệu chỉnh lượng hóa trọng số mạng nơ-ron sau huấn luyện — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Lower_Bounds_on_Layerwise_Cali|Lower Bounds on Layerwise Calibration Error in Post-Training Neural-Network Weight Quantization]] · [link](https://arxiv.org/abs/2612.31837) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Giữ hiệu chỉnh bộ phát hiện trong video tín hiệu thấp]]