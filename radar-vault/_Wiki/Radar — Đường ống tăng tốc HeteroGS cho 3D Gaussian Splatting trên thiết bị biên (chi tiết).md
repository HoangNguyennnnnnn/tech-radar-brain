---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-27'
status: draft
source_count: 1
---

# Đường ống tăng tốc HeteroGS cho 3D Gaussian Splatting trên thiết bị biên — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đường ống tăng tốc HeteroGS cho 3D Gaussian Splatting trên thiết bị biên]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Tái tạo cảnh 3D thời gian thực bằng 3D Gaussian Splatting (3DGS) gặp rào cản lớn trên thiết bị di động/biên do thao tác Alpha Blending tiêu tốn quá nhiều băng thông bộ nhớ. Khung HeteroGS giải quyết bằng cách chia tải: GPU chỉ chịu trách nhiệm render hình ảnh ở độ phân giải thấp để giảm áp lực tính toán, sau đó chuyển dữ liệu qua cơ chế bộ nhớ không-sao-chép (Zero-copy) sang bộ tăng tốc Deep Learning Accelerator (DLA) để khôi phục độ phân giải cao bằng AI. Sự kết hợp song song này giúp tối đa hóa công suất phần cứng trên dòng chip NVIDIA Jetson AGX Orin.

---

## Nguồn (1)
- [[2026-12-10_radar_HeteroGS_Heterogeneous_GPU-DLA|HeteroGS : Heterogeneous GPU-DLA Acceleration for Real-Time 3D Gaussian Splatting on Edge Devices]] · [link](https://arxiv.org/abs/2612.14477) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — BlitzGS- 3D Gaussian Splatting quy mô thành phố]]