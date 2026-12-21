---
type: note
aliases:
- 3D Gaussian Splatting
- CalibGS
- H-MoGe
- C2F-GCR
- Point Cloud Segmentation
- Sparse 3D Forecasting
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
updated: '2026-12-21'
---

# Vision 3D, Hình học & Tái tạo Hình ảnh

> 📄 Thông tin · 5 nguồn · 🗓 🆕 Mới 2026-12-04

## Điểm chính

- CalibGS cải thiện kỹ thuật 3D Gaussian Splatting (3DGS) bằng cơ chế hoàn thiện hình học có hiệu chỉnh, giảm 31,4% khoảng cách Chamfer trên DTU.
- H-MoGe khai thác kích thước cơ thể người làm điểm tựa tỷ lệ vật lý để tinh chỉnh độ sâu và hình học 3D đơn nhãn (monocular depth).
- C2F-GCR áp dụng phương pháp sinh hai giai đoạn Coarse-to-Fine để tái tạo khuôn mặt từ hộp hình sọ người với độ tương đồng 94%.
- HDBA phân tách hai nhánh thích ứng để phân đoạn đám mây điểm (point cloud) khi có dịch chuyển miền và chênh lệch lớp dữ liệu.
- Kỹ thuật rigid annotation proxy thiết lập bộ benchmark 3D forecasting từ [[Radar — Xe tự hành và physical AI — dữ liệu tổng hợp, cảnh nguy hiểm, mô hình trên xe|LiDAR]] trên nuScenes gồm 34.149 keyframe.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Vision 3D, Hình học & Tái tạo Hình ảnh (chi tiết)|Vision 3D, Hình học & Tái tạo Hình ảnh — chi tiết]]

## Nguồn (5)
- [[2026-12-04_radar_Human-in-the-Loop_Dual-Branch_|Human-in-the-Loop Dual-Branch Adaptation for Point Cloud Semantic Segmentation Under Domain Shift and Class Mismatch]] · [link](https://arxiv.org/abs/2612.03265) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_H-MoGe_Leveraging_Human-Scale_|H-MoGe: Leveraging Human-Scale Cues for Metric Monocular Geometry]] · [link](https://arxiv.org/abs/2612.03132) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Forecasting_ROI-Local_Sparse_3|Forecasting ROI-Local Sparse 3D Geometry with Rigid Annotation Proxies]] · [link](https://arxiv.org/abs/2612.03161) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_CalibGS_Calibrated_Selective_G|CalibGS: Calibrated Selective Geometric Completion for 3D Gaussian Splatting]] · [link](https://arxiv.org/abs/2612.03163) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_C2F-GCR_A_Coarse-to-Fine_Two-S|C2F-GCR: A "Coarse-to-Fine" Two-Stage Generative Method for Craniofacial Reconstruction]] · [link](https://arxiv.org/abs/2612.03283) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Thị giác Máy tính, Mô hình Người 3D và Tái tạo Cảnh 3D]]
- [[Radar — Công nghệ Tái tạo 3D-4D, Đồ họa Máy tính và Thị giác Máy tính]]
- [[Radar — Công nghệ Tạo và Tái dựng Hình ảnh 3D]]
- [[Radar — Thị giác 3D — Gaussian Splatting, tái dựng 4D, vật có khớp, camera]]
- [[Radar — Thị giác Máy tính, Xử lý Video và Tái tạo Hình ảnh]]