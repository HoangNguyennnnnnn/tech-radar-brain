---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-27
---

# HyViGS-SLAM: Hệ thống SLAM kết hợp định vị cổ điển và Foundation Model — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — HyViGS-SLAM- Hệ thống SLAM kết hợp định vị cổ điển và Foundation Model]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Các hệ thống Gaussian SLAM hiện nay thường gặp bế tắc giữa độ chính xác định vị, chất lượng render và hiệu năng tính toán. [[Radar — HyViGS-SLAM- Hệ thống SLAM kết hợp định vị cổ điển và Foundation Model|HyViGS-SLAM]] giải bài toán bằng cách phân tách công việc: thuật toán quán tính cổ điển đảm nhận phần định vị nhanh nhẹn, trong khi mô hình nền tảng hình học đảm nhận việc dựng chiều sâu không gian. Kiến trúc này giúp ứng dụng chạy mượt mà trên thiết bị phần cứng giới hạn mà vẫn giữ bản đồ 3D sắc nét.

---

## Nguồn (1)
- [[2026-12-26_radar_HyViGS-SLAM_Hybrid_Gaussian_Sp|HyViGS-SLAM: Hybrid Gaussian Splatting SLAM with Classical Visual-Inertial Estimation and Geometric Foundation Model]] · [link](https://arxiv.org/abs/2612.41122) · 📅 Fri, 25 Dec 2026 00:00:00 -0500