---
type: note
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-30'
---

# BlitzGS: 3D Gaussian Splatting quy mô thành phố — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — BlitzGS- 3D Gaussian Splatting quy mô thành phố]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Huấn luyện cảnh 3D cỡ đại như thành phố tốn nhiều tài nguyên GPU do số lượng điểm Gaussian quá lớn gây tắc nghẽn bộ nhớ và giao tiếp mạng. [[Radar — BlitzGS- 3D Gaussian Splatting quy mô thành phố|BlitzGS]] tối ưu hóa ở 3 cấp độ: hệ thống (chia tải GPU thông minh), mô hình (loại bỏ các Gaussian không đóng góp vào mất mát) và góc nhìn (chỉ render các điểm phù hợp khoảng cách). Nhờ đó, thời gian huấn luyện giảm từ nhiều giờ xuống còn hàng chục phút mà chất lượng tái tạo 3D không bị suy giảm.

---

## Nguồn (1)
- [[2026-12-26_radar_BlitzGS_City-Scale_Gaussian_Sp|BlitzGS: City-Scale Gaussian Splatting at Lightning Speed]] · [link](https://arxiv.org/abs/2605.13794) · 📅 Fri, 25 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Thuật toán FlashSfM tái dựng 3D siêu nhanh cho 3D Gaussian Splatting]]