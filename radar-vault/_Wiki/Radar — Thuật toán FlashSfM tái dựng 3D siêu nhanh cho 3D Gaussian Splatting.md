---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- FlashSfM
- Structure from Motion
- 3D Gaussian Splatting
- Bundle Adjustment
- RTX 4090
updated: '2026-12-30'
status: draft
source_count: 1
---

# Thuật toán FlashSfM tái dựng 3D siêu nhanh cho 3D Gaussian Splatting

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-30

## Điểm chính

- Phát triển hệ thống Structure-from-Motion (SfM) chạy toàn bộ tính toán trên GPU trong các batch lớn, không sử dụng thành phần học máy (learned components).
- Sử dụng các thuật toán kinh điển: SIFT, thuật toán 5 điểm, bình trung quay, ước tính vị trí lồi và dense Schur-complement bundle adjustment.
- Đạt tốc độ tính toán tư thế camera (camera poses) trung bình 0,42 giây trên 9 cảnh của Mip-NeRF 360 với card đồ họa RTX 4090.
- Kết hợp với InstantGS chuyển đổi ảnh chụp thành mô hình 3D Gaussian hoàn chỉnh trong 0,95 giây (hoặc 1,81 giây cho chất lượng cao).
- Phát hành mã nguồn mở dưới tên FlashSfM trên GitHub.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Thuật toán FlashSfM tái dựng 3D siêu nhanh cho 3D Gaussian Splatting (chi tiết)|Thuật toán FlashSfM tái dựng 3D siêu nhanh cho 3D Gaussian Splatting — chi tiết]]

## Nguồn (1)
- [[2026-12-30_radar_Subsecond_Structure_from_Motio|Subsecond Structure from Motion: From Photos to Trained Gaussians in About One Second]] · [link](https://arxiv.org/abs/2612.45186) · 📅 Tue, 29 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — BlitzGS- 3D Gaussian Splatting quy mô thành phố (chi tiết)]]
- [[Radar — 4. Đồ họa 3D & Gaussian Splatting]]
- [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera]]