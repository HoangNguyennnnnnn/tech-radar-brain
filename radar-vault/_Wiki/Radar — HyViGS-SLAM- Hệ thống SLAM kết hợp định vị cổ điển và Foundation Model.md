---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- HyViGS-SLAM
- SLAM
- 3D Gaussian Splatting
- Geometric Foundation Model
- Visual-Inertial
updated: '2026-12-27'
status: draft
source_count: 1
---

# HyViGS-SLAM: Hệ thống SLAM kết hợp định vị cổ điển và Foundation Model

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Đề xuất HyViGS-SLAM kết hợp ước tính thị giác-quán tính cổ điển với Geometric Foundation Model (GFM) trong kiến trúc bất đồng bộ.
- Bộ ước tính cổ điển chịu trách nhiệm xác định vị trí (pose) theo thời gian thực với chi phí tính toán thấp.
- Mô hình GFM suy luận trực tiếp để cung cấp dữ liệu hình học dày đặc (dense geometric priors) cho việc dựng bản đồ Gaussian.
- Tốc độ xử lý khung hình cao gấp 2.36 đến 3.02 lần so với VINGS-Mono và VIGS-SLAM trên bộ dữ liệu ORI.
- Giảm dung lượng bộ nhớ GPU đỉnh (peak GPU memory) từ 57.9% đến 71.8%.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — HyViGS-SLAM- Hệ thống SLAM kết hợp định vị cổ điển và Foundation Model (chi tiết)|HyViGS-SLAM: Hệ thống SLAM kết hợp định vị cổ điển và Foundation Model — chi tiết]]

## Nguồn (1)
- [[2026-12-26_radar_HyViGS-SLAM_Hybrid_Gaussian_Sp|HyViGS-SLAM: Hybrid Gaussian Splatting SLAM with Classical Visual-Inertial Estimation and Geometric Foundation Model]] · [link](https://arxiv.org/abs/2612.41122) · 📅 Fri, 25 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Định vị Xe Tự hành Trong Môi trường Mất Tín hiệu Định vị Vệ tinh]]
- [[Radar — Hệ thống SLAM Hợp tác Đa Robot Không Phụ thuộc Hạ tầng]]
- [[Radar — Hệ thống SLAM Hợp tác Đa Robot Không Phụ thuộc Hạ tầng (chi tiết)]]