---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- BlitzGS
- 3D Gaussian Splatting
- Distributed Training
- City-Scale
- Level-of-Detail
updated: '2026-12-27'
status: draft
source_count: 1
---

# BlitzGS: 3D Gaussian Splatting quy mô thành phố

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Ra mắt khung làm việc phân tán BlitzGS giúp huấn luyện 3D Gaussian Splatting diện rộng ở quy mô thành phố chỉ trong vài chục phút.
- Phân chia (shard) các Gaussian giữa các GPU theo chỉ số chẵn lẻ thay vì phân khối không gian, loại bỏ trùng lặp dữ liệu.
- Kiểm soát số lượng Gaussian bằng cơ chế cắt tỉa dựa trên điểm tầm quan trọng và cổng chặn khởi tạo (spawn gate).
- Tích hợp cổng LOD (Level-of-Detail) theo khoảng cách để lọc bớt các điểm Gaussian active khi render từng góc quay.
- Tốc độ huấn luyện nhanh hơn gần 1 cấp độ vạn (order of magnitude) so với các giải pháp hiện hành trên cùng phần cứng.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — BlitzGS- 3D Gaussian Splatting quy mô thành phố (chi tiết)|BlitzGS: 3D Gaussian Splatting quy mô thành phố — chi tiết]]

## Nguồn (1)
- [[2026-12-26_radar_BlitzGS_City-Scale_Gaussian_Sp|BlitzGS: City-Scale Gaussian Splatting at Lightning Speed]] · [link](https://arxiv.org/abs/2605.13794) · 📅 Fri, 25 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Đường ống tăng tốc HeteroGS cho 3D Gaussian Splatting trên thiết bị biên (chi tiết)]]