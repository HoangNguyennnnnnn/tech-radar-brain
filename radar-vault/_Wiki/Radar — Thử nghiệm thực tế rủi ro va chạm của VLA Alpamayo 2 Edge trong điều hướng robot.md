---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Alpamayo 2 Edge
- ROS 2 Nav2
- Vision-Language-Action
- Unitree G1
- Unitree Go2
- LiDAR Shield
updated: '2026-12-27'
status: draft
source_count: 1
---

# Thử nghiệm thực tế rủi ro va chạm của VLA Alpamayo 2 Edge trong điều hướng robot

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Vấn đề

- Mô hình Vision-Language-Action (VLA) Alpamayo 2 Edge của NVIDIA hoạt động kém xa các hệ thống điều hướng truyền thống (Nav2) trong môi trường thực tế, đạt tỷ lệ thành công cực thấp (6.7%) và tỷ lệ va chạm rất cao (70.8%). · 🗓 2026-12-27
- Việc bổ sung tấm chắn an toàn LiDAR (LiDAR safety shield) vào Alpamayo không giúp cải thiện an toàn mà còn làm giảm tỷ lệ thành công xuống 4.2%, đồng thời làm tăng số lần ngã và va chạm của robot. · 🗓 2026-12-27

## Điểm chính

- Đánh giá 540 mô phỏng vòng kín so sánh Alpamayo zero-shot, Alpamayo + LiDAR shield và ROS 2 Nav2 trên 2 robot (Unitree G1, Go2) trong 2 trình mô phỏng (MuJoCo, IsaacSim).
- Ở thiết lập camera mặc định, Nav2 đạt tỷ lệ thành công 76.7% với 0 lần ngã, trong khi Alpamayo chỉ đạt 6.7% và va chạm trong 70.8% số lần chạy.
- Tùy chỉnh góc camera của robot G1 trùng với thiết lập benchmark của Alpamayo giúp tăng tỷ lệ thành công từ 8.3% lên 43.3%, nhưng vẫn thấp hơn Nav2 (70.0%).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Thử nghiệm thực tế rủi ro va chạm của VLA Alpamayo 2 Edge trong điều hướng robot (chi tiết)|Thử nghiệm thực tế rủi ro va chạm của VLA Alpamayo 2 Edge trong điều hướng robot — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Can_NVIDIA_Alpamayo2-Edge-Robo|Can NVIDIA Alpamayo2-Edge-Robotics Replace Nav2? Lessons from Testing a Vision-Language-Action Model for Indoor Navigation]] · [link](https://arxiv.org/abs/2612.31680) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Xe tự hành và physical AI — dữ liệu tổng hợp, cảnh nguy hiểm, mô hình trên xe]]