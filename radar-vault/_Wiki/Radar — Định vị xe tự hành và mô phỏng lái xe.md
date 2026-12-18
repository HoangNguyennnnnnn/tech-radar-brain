---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- WOLF
- Speculative Rendering
- Visual-Wheel Odometry
- Autonomous Driving Simulator
- GRPO
updated: '2026-12-18'
status: draft
source_count: 2
---

# Định vị xe tự hành và mô phỏng lái xe

> 🔬 Nghiên cứu · 2 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- WOLF kết hợp mô hình nền tảng độ sâu đơn thị giác để nâng đo khoảng cách bánh xe SE(2) lên SE(3), giảm 18.3% sai số trôi dọc z (RPEz).
- Speculative Rendering ứng dụng cơ chế speculative decoding vào trình mô phỏng lái xe sinh tọa độ, giảm 42% chi phí GPU-giờ để tạo dữ liệu rollout.
- Speculative Rendering giúp hạ độ trễ trung bình mỗi bước mô phỏng từ 364 ms xuống 138 ms khi hậu huấn luyện (post-training) AutoVLA.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Định vị xe tự hành và mô phỏng lái xe (chi tiết)|Định vị xe tự hành và mô phỏng lái xe — chi tiết]]

## Nguồn (2)
- [[2026-12-10_radar_WOLF_Monocular_Visual-Wheel_Od|WOLF: Monocular Visual-Wheel Odometry with SE(3)-Lifted Wheel Motion using Foundation Model-based Ground Surface Estimation]] · [link](https://arxiv.org/abs/2612.14306) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Scalable_Rollout_Generation_fo|Scalable Rollout Generation for Generative Driving Simulators]] · [link](https://arxiv.org/abs/2612.13933) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Định vị Xe Tự hành Trong Môi trường Mất Tín hiệu Định vị Vệ tinh]]
- [[Radar — Mô hình dự báo và điều khiển xe tự hành]]
- [[Radar — Giám sát, lọc an toàn và tự cải thiện chính sách robot]]