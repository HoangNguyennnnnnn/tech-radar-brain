---
aliases:
- SplitFT
- Split Federated Fine-Tuning
- Pipeline Parallelism
- Device-Server System
- Edge Devices
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: 2026-12-15
---

# Khung tinh chỉnh liên kết SplitFT cho thiết bị biên không đồng nhất

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- SplitFT là khung tinh chỉnh liên kết tách biệt (split federated fine-tuning) cho phép song song hóa đường ống (pipeline parallelism) bằng cách loại bỏ phép lan truyền ngược (backward pass) trên thiết bị biên.
- Giải quyết sự không đồng nhất về hệ thống và dữ liệu bằng cách tự động điều chỉnh lớp tách (split layer) và sử dụng cơ chế vá [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] (feature patching).
- Đánh giá thực nghiệm trên hệ thống thực gồm 80 thiết bị [[NVIDIA]] [[Radar — Giải pháp AI biên trên nền tảng phần cứng NVIDIA Jetson|Jetson]].
- Tăng tốc độ tinh chỉnh từ 1.65x đến 2.98x và cải thiện độ chính xác mô hình từ 1.9% đến 3.7% so với các phương pháp cơ sở.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung tinh chỉnh liên kết SplitFT cho thiết bị biên không đồng nhất (chi tiết)|Khung tinh chỉnh liên kết SplitFT cho thiết bị biên không đồng nhất — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_SplitFT_Device-Server_Pipeline|SplitFT: Device-Server Pipeline Parallelism for Heterogeneity-Aware Split Federated Fine-Tuning]] · [link](https://arxiv.org/abs/2612.17989) · 📅 Mon, 14 Dec 2026 00:00:00 -0500