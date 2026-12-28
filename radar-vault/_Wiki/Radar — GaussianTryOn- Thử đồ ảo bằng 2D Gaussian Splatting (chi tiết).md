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

# GaussianTryOn: Thử đồ ảo bằng 2D Gaussian Splatting — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — GaussianTryOn- Thử đồ ảo bằng 2D Gaussian Splatting]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Các phương pháp thử đồ ảo hiện tại dựa trên uốn cong ảnh (warping) hay sinh nhiễu (diffusion) thường làm nhòe chi tiết hoa văn hoặc tạo vết lỗi ở ranh giới trang phục. [[Radar — GaussianTryOn- Thử đồ ảo bằng 2D Gaussian Splatting|GaussianTryOn]] tận dụng [[Radar — GaussianTryOn- Thử đồ ảo bằng 2D Gaussian Splatting|2D Gaussian Splatting]] để dựng trang phục lên cơ thể người theo dạng hình học 3D nén. Kỹ thuật này giúp giữ nguyên các họa tiết nhỏ, nếp gấp trang phục và [[Radar — Nhận dạng thị giác — theo dõi bằng SAM 3, đếm vật, nhận dạng người, video|nhận dạng người]] dùng với thời gian suy luận ngắn hơn nhiều so với việc tạo ảnh bằng Diffusion.

---

## Nguồn (1)
- [[2026-12-23_radar_GaussianTryOn_2D_Gaussian_Spla|GaussianTryOn: 2D Gaussian Splatting for Image-Based Virtual Try-On]] · [link](https://arxiv.org/abs/2612.31930) · 📅 Tue, 22 Dec 2026 00:00:00 -0500