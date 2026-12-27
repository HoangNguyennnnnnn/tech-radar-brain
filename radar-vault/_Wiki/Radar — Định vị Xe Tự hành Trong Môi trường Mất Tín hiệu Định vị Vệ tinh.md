---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- Visual Navigation
- cuVSLAM
- Encoder Fusion
- GNSS-Denied
- Autonomous Vehicles
- Visual Odometry
updated: '2026-12-27'
status: draft
source_count: 2
---

# Định vị Xe Tự hành Trong Môi trường Mất Tín hiệu Định vị Vệ tinh

> 📄 Thông tin · 2 nguồn · 🗓 🆕 Mới 2026-12-18

## Điểm chính

- Khung điều hướng thị giác máy ảnh nổi (stereo) kết hợp thuật toán XGBoost cho phép dự đoán dịch chuyển toàn cục của xe khi bị mất GNSS.
- Tích hợp chặt chẽ bộ đo chiều dài bánh xe (wheel encoder) vào bộ giải cuVSLAM giúp khắc phục hiện tượng trôi vị trí và mất tỷ lệ khoảng cách tuyệt đối.
- cuVSLAM kết hợp encoder giảm sai số vị trí tuyệt đối từ 0.242 m xuống 0.097 m trên tập dữ liệu chuẩn robot AMR và giảm 3.8 lần sai số trên nuScenes.
- Thời gian xử lý mỗi khung hình của cuVSLAM duy trì dưới 2 ms, đảm bảo khả năng vận hành thời gian thực.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Định vị Xe Tự hành Trong Môi trường Mất Tín hiệu Định vị Vệ tinh (chi tiết)|Định vị Xe Tự hành Trong Môi trường Mất Tín hiệu Định vị Vệ tinh — chi tiết]]

## Nguồn (2)
- [[2026-12-18_radar_Stereo_Visual_Navigation_for_G|Stereo Visual Navigation for Global Displacement Prediction of Autonomous Vehicles in GNSS-Compromised Environments]] · [link](https://arxiv.org/abs/2612.25559) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Industrial-Grade_Visual_Odomet|Industrial-Grade Visual Odometry: Tightly Coupled Encoder Fusion in cuVSLAM]] · [link](https://arxiv.org/abs/2612.25196) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — HyViGS-SLAM- Hệ thống SLAM kết hợp định vị cổ điển và Foundation Model]]
- [[Radar — Định vị xe tự hành và mô phỏng lái xe]]
- [[Radar — Hệ thống SLAM Hợp tác Đa Robot Không Phụ thuộc Hạ tầng]]