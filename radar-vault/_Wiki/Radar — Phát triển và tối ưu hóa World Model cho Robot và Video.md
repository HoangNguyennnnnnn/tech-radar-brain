---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
aliases:
- Action-Conditioned World Model
- DreamTamer
- WorldZero
- CadenceKV
- Tactile World Model
- BDM
- Mixture-of-Transformers
updated: '2026-12-27'
status: draft
source_count: 6
---

# Phát triển và tối ưu hóa World Model cho Robot và Video

> 📈 Xu hướng · 6 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- DreamTamer áp dụng RL post-training tập trung vào các bước khuếch tán đầu (early denoising steps) để giảm biến động dự đoán kết quả thao tác robot.
- Mô hình thế giới đa góc nhìn tích hợp kiến trúc Mixture-of-Transformers (MoT) dự đoán đồng thời hình ảnh quan sát và quỹ đạo 3D với độ tăng PSNR ~2.2 dB.
- WorldZero tự xây dựng dữ liệu giám sát từ hiệu chỉnh góc quay camera thu được qua rollout, giảm lỗi xoay góc từ 11.99° xuống 4.13°.
- CadenceKV giải phóng 64% bộ nhớ KV cache trên GPU và tăng tốc 1.90 lần cho video autoregressive dài thông qua nạp trước KV cache dự đoán.
- BDM (Bin Dynamics Model) dự đoán đồng thời chuỗi lực/mô-men xoắn (F/T) và vector DINO thị giác, giảm sai số quỹ đạo CRPS tới 75%.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phát triển và tối ưu hóa World Model cho Robot và Video (chi tiết)|Phát triển và tối ưu hóa World Model cho Robot và Video — chi tiết]]

## Nguồn (6)
- [[2026-12-27_radar_DreamTamer_From_Lucky_Samples_|DreamTamer: From Lucky Samples to Reliable Futures in Action Conditioned World Models]] · [link](https://arxiv.org/abs/2612.39173) · 📅 2026-12-25T00:00:00.000Z
- [[2026-12-23_radar_Learning_Action-Conditioned_Wo|Learning Action-Conditioned World Model through Point Trajectory Forecasting]] · [link](https://arxiv.org/abs/2612.31674) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_WorldZero_Mastering_Camera_Con|WorldZero: Mastering Camera Control from Its Own Dreams]] · [link](https://arxiv.org/abs/2612.31390) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_CadenceKV_Efficient_Long-Horiz|CadenceKV: Efficient Long-Horizon Robotic World Modeling via Predictive KV Cache Offloading]] · [link](https://arxiv.org/abs/2612.31771) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Tactile_World_Models_for_Robot|Tactile World Models for Robotic Grasping and Manipulation]] · [link](https://arxiv.org/abs/2612.32297) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_I_Feel_How_You_See_A_Dynamics_|I Feel How You See: A Dynamics Model for Predicting Forces and Kinematics for High-Touch Robotic Manipulation]] · [link](https://arxiv.org/abs/2612.31969) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung thế giới và mô hình hành động thế giới trong robot]]
- [[Radar — Mô hình thế giới và học chính sách ẩn cho robot]]
- [[Radar — Mô hình thế giới trong dự đoán động lực học robot]]