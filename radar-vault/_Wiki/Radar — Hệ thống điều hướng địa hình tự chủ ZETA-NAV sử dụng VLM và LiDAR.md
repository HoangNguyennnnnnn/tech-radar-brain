---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- ZETA-NAV
- Zero-Shot Navigation
- Traversability-Aware
- Vision-Language Model
- Off-Road Environments
- LiDAR
updated: '2026-12-19'
status: draft
source_count: 1
---

# Hệ thống điều hướng địa hình tự chủ ZETA-NAV sử dụng VLM và LiDAR

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- ZETA-NAV là khung điều hướng tự chủ zero-shot cho xe tự lái ở địa hình phức tạp không bằng phẳng mà không cần huấn luyện theo miền (domain-specific).
- Kết hợp mô hình thị giác-ngôn ngữ (VLM) với phân đoạn ngữ nghĩa mở để xác định khả năng di chuyển (traversability) của địa hình và kết hợp dữ liệu LiDAR lập bản đồ chi phí.
- Cơ chế phản hồi theo độ không chắc chắn (uncertainty-driven feedback) chỉ truy vấn VLM khi phát hiện vùng đất lạ.
- Đạt tỷ lệ thành công 100%, 0 va chạm qua 150 thử nghiệm mô phỏng, giảm 90.2% số lần phải gọi VLM so với việc truy vấn theo chu kỳ cố định.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hệ thống điều hướng địa hình tự chủ ZETA-NAV sử dụng VLM và LiDAR (chi tiết)|Hệ thống điều hướng địa hình tự chủ ZETA-NAV sử dụng VLM và LiDAR — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_ZETA-NAV_Zero-Shot_Traversabil|ZETA-NAV: Zero-Shot Traversability-Aware Navigation for Uncertain Off-Road Environments]] · [link](https://arxiv.org/abs/2612.18174) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Autonomous Driving & Navigation]]
- [[Radar — Điều hướng và lập bản đồ cho robot dựa trên thị giác - ngôn ngữ]]