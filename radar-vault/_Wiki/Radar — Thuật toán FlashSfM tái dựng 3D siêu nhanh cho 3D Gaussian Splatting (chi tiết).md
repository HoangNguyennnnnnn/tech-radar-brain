---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-30
status: draft
source_count: 1
---

# Thuật toán FlashSfM tái dựng 3D siêu nhanh cho 3D Gaussian Splatting — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thuật toán FlashSfM tái dựng 3D siêu nhanh cho 3D Gaussian Splatting]] · 1 nguồn · 🗓 2026-12-30

## Tổng hợp đầy đủ

Mặc dù thời gian huấn luyện mô hình 3D Gaussian Splatting hiện đã giảm xuống dưới 1 giây, nhưng bước tính toán tư thế camera (Structure-from-Motion - SfM) trước đó thường tốn vài phút. Nghiên cứu mới giới thiệu FlashSfM, giải pháp đẩy toàn bộ quy trình SfM — từ giải mã ảnh đến bundle adjustment — xử lý theo lô lớn trực tiếp trên 1 GPU duy nhất.

FlashSfM loại bỏ hoàn toàn các mô hình học máy phức tạp để quay lại tối ưu các giải thuật hình học kinh điển như SIFT, 5-point algorithm và Schur-complement bundle adjustment. Với card đồ họa thương mại RTX 4090, FlashSfM tính toán tư thế camera từ các tệp ảnh thô chỉ mất trung bình 0,42 giây. Khi kết hợp cùng InstantGS, toàn bộ quy trình từ tệp ảnh chụp đến mô hình 3D hoàn chỉnh chỉ mất 0,95 giây trên 13 cảnh tiêu chuẩn, thiết lập kỷ lục tốc độ mới trong lĩnh vực tái tạo 3D.

---

## Nguồn (1)
- [[2026-12-30_radar_Subsecond_Structure_from_Motio|Subsecond Structure from Motion: From Photos to Trained Gaussians in About One Second]] · [link](https://arxiv.org/abs/2612.45186) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
