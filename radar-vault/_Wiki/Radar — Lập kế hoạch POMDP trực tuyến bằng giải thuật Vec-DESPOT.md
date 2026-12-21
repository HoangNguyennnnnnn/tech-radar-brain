---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-summary]
aliases: ["Vec-DESPOT", "POMDP Planning", "SIMD Vectorization", "Belief-Tree Search", "Online Planning"]
updated: 2026-12-21
status: draft
source_count: 1
---

# Lập kế hoạch POMDP trực tuyến bằng giải thuật Vec-DESPOT

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-21

## Điểm chính

- Vec-DESPOT là bộ lập kế hoạch POMDP chạy trên CPU, ứng dụng kỹ thuật vectơ hóa SIMD cho toàn bộ quá trình tìm kiếm cây niềm tin vòng lặp đóng.
- Hỗ trợ cả mô hình POMDP số và ký hiệu; sắp xếp dữ liệu dạng Structure-of-Arrays (SoA).
- Đạt tỷ lệ thành công gần 100% chỉ với 0.1 giây lập kế hoạch cho mỗi quyết định.
- Tăng tốc độ xây dựng cây niềm tin lên tới 789.7 lần so với DESPOT tuần tự trên các tác vụ quy mô gia đình.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lập kế hoạch POMDP trực tuyến bằng giải thuật Vec-DESPOT (chi tiết)|Lập kế hoạch POMDP trực tuyến bằng giải thuật Vec-DESPOT — chi tiết]]

## Nguồn (1)
- [[2026-12-16_radar_Vec-DESPOT_Vectorized_Belief-T|Vec-DESPOT: Vectorized Belief-Tree Search on CPUs for Online POMDP Planning]] · [link](https://arxiv.org/abs/2612.19910) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
