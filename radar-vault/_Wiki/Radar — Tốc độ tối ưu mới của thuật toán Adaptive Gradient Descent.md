---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["Adaptive Gradient Descent", "Optimization Theory", "Silver Stepsize", "Convex Minimization"]
updated: 2026-12-27
status: draft
source_count: 1
---

# Tốc độ tối ưu mới của thuật toán Adaptive Gradient Descent

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Xây dựng chính sách bước nhảy thích ứng (adaptive stepsize policy) đạt tốc độ hội tụ $O(T^{-51/40})$ cho tối ưu hóa lồi mượt.
- Tốc độ $51/40 = 1.275$ chính thức vượt qua giới hạn lý thuyết s ≈ 1.2716 của lịch trình Silver Stepsize Schedule.
- Chỉ sử dụng một lần đánh giá oracle bậc nhất (first-order oracle) cho mỗi vòng lặp.
- Chứng minh sự tách biệt đa thức (polynomial separation) về độ phức tạp oracle giữa thuật toán thích ứng và thuật toán cố định.
- Mở rộng kết quả sang cả lịch trình ngẫu nhiên và cải thiện độ phụ thuộc vào số điều kiện (condition number).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tốc độ tối ưu mới của thuật toán Adaptive Gradient Descent (chi tiết)|Tốc độ tối ưu mới của thuật toán Adaptive Gradient Descent — chi tiết]]

## Nguồn (1)
- [[2026-12-26_radar_Adaptive_Gradient_Descent_Brea|Adaptive Gradient Descent Breaks the Silver Rate]] · [link](https://arxiv.org/abs/2612.38130) · 📅 2026-12-25T00:00:00.000Z
