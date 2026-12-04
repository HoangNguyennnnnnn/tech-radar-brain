---
source_count: 1
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-08-23
---

# Nghiên cứu loại bỏ hành vi từ chối của mô hình ngôn ngữ lớn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu loại bỏ hành vi từ chối của mô hình ngôn ngữ lớn]] · 1 nguồn · 🗓 2026-08-23

## Tổng hợp đầy đủ

- **Kỹ thuật can thiệp mô hình không cần tinh chỉnh**:
  - `OBLITERATUS` (42) cung cấp một quy trình hoàn chỉnh từ việc thăm dò các trạng thái ẩn (hidden states) của mô hình để định vị hướng từ chối (refusal directions), sử dụng nhiều chiến lược trích xuất như PCA, mean-difference, phân rã [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|sparse autoencoder]] và whitened SVD.
  - Công cụ cho phép can thiệp trực tiếp vào trọng số mô hình để loại bỏ rào cản từ chối nhân tạo nhưng vẫn bảo tồn năng lực ngôn ngữ cốt lõi của mô hình.
  - Người dùng có thể trải nghiệm trực tiếp trên HuggingFace Spaces (chạy trên ZeroGPU). Khi bật tính năng đo lường từ xa (telemetry), mỗi lượt chạy sẽ đóng góp dữ liệu hiệu năng và hướng từ chối của các kiến trúc mô hình khác nhau vào một tập dữ liệu nghiên cứu cộng đồng.

## Nguồn (1)
- [[2026-08-22_radar_elder-pliniusOBLITERATUS|elder-plinius/OBLITERATUS]] · [link](https://github.com/elder-plinius/OBLITERATUS)