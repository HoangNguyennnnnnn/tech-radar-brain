---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-17
---

# Công nghệ dựng hình thần kinh trong DirectX Shader Model 6.10 — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ dựng hình thần kinh trong DirectX Shader Model 6.10]] · 1 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Microsoft và [[NVIDIA]] công bố loạt cập nhật lớn cho các nhà phát triển game tập trung vào công nghệ dựng hình thần kinh (neural rendering). Đáng chú ý nhất là việc Microsoft chính thức phát hành phiên bản diện rộng (GA) của API [[Radar — Công nghệ dựng hình thần kinh trong DirectX Shader Model 6.10|DirectX Linear Algebra]] (LinAlg) nằm trong Shader Model 6.10 (thuộc gói Agility SDK 1.621). LinAlg hợp nhất tính năng Cooperative Vectors và WaveMMA, cho phép tính toán trực tiếp các phép toán đại số tuyến tính của mạng thần kinh ngay trên GPU thông qua ngôn ngữ HLSL.

Nhờ có API này trong NVIDIA RTX Kit, hãng Traverse Research đã chạy thành công mô hình ước tính phản xạ ánh sáng đa chiều (neural radiance cache) trực tiếp trong shader của công cụ kiểm thử Evolve. Song song đó, NVIDIA đã mở mã nguồn toàn bộ thư viện mô phỏng mặt nước [[Radar — Công nghệ dựng hình thần kinh trong DirectX Shader Model 6.10|WaveWorks 2.2]], đồng thời tiết lộ cách studio The Coalition áp dụng công nghệ [[Radar — Công nghệ dựng hình thần kinh trong DirectX Shader Model 6.10|RTX Mega Geometry]] trong dự án game Gears of War: E-Day để đưa các lưới Nanite độ chi tiết cao vào hệ thống đổ bóng ray-tracing thời gian thực.

## Nguồn (1)
- [[2026-12-17_radar_Whats_New_for_Game_Developers_|What’s New for Game Developers: DirectX Shader Model 6.10 and RTX Mega Geometry]] · [link](https://developer.nvidia.com/blog/whats-new-for-game-developers-directx-shader-model-6-10-and-rtx-mega-geometry/) · 📅 2026-12-14T23:17:01Z