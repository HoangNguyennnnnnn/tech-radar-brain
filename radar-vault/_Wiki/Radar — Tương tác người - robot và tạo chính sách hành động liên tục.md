---
aliases:
- Gaze-Aware VLM
- DSAL
- NoMaD
- Dynamic Trajectory
- Continuous Action Learning
- Flow-Matching
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-16'
---

# Tương tác người - robot và tạo chính sách hành động liên tục

> 🔬 Nghiên cứu · 4 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- Gaze-Aware VLMs nhúng ánh mắt người dùng vào VLM giúp robot xác định đúng vật thể được đề cập trong các chỉ dẫn mơ hồ ("dọn cái đó đi").
- DSAL (Dynamics-Supervised Continuous Action Learning) đưa tính liên tục vào cấp độ giám sát thông qua nghiệm giải tích ODE, tăng tốc độ inference của action head từ 8.93 lần đến 12.56 lần.
- Phương pháp mã hóa ý định thô vào nhiễu nguồn của Flow-Matching giúp tách biệt hướng di chuyển tổng thể với chi tiết hành động, tăng tỷ lệ thành công khi bay qua cổng của drone từ 58% lên 92%.
- Tinh chỉnh encoder thị giác và up-weight token ngữ cảnh giúp chính sách điều hướng NoMaD tăng tỷ lệ tránh chướng ngại vật trong [[Radar — Mô hình AI Tự lái và Lập bản đồ Xe tự hành|CARLA]] từ 15% lên 58.3%.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tương tác người - robot và tạo chính sách hành động liên tục (chi tiết)|Tương tác người - robot và tạo chính sách hành động liên tục — chi tiết]]

## Nguồn (4)
- [[2026-12-10_radar_Gaze-Aware_VLMs_for_Object_Gro|Gaze-Aware VLMs for Object Grounding in Human-Robot Interaction]] · [link](https://arxiv.org/abs/2612.14553) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Improving_Obstacle_Avoidance_i|Improving Obstacle Avoidance in NoMaD: Training-Free and Expert-Guided Fine-Tuning]] · [link](https://arxiv.org/abs/2612.14329) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Dynamism_of_a_Trajectory_Encod|Dynamism of a Trajectory: Encoding Coarse Intent into the Source of Flow-Matching Policies]] · [link](https://arxiv.org/abs/2612.13884) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Dynamics-Supervised_Continuous|Dynamics-Supervised Continuous Action Learning]] · [link](https://arxiv.org/abs/2612.14443) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Robot điều khiển và Điều hướng tự hành]]
- [[Radar — Bộ kiểm thử CoVL-Bench cho xe tự lái hợp tác]]
- [[Radar — Khung GeoAct giải mã hành động hình học cho mô hình VLA]]
- [[Radar — Điều khiển chuyển động và tự điều chỉnh cho Robot hình người]]
- [[Radar — Điều khiển bàn tay robot khéo léo và tương tác vật thể]]