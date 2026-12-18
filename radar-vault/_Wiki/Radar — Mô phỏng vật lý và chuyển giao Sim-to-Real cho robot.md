---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Sim-to-Real
- SLA-TriMix
- RobotDLSS
- NablaEngine
- MuJoCo
- Soft-Contact Dynamics
updated: '2026-12-18'
status: draft
source_count: 3
---

# Mô phỏng vật lý và chuyển giao Sim-to-Real cho robot

> 🔬 Nghiên cứu · 3 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- SLA-TriMix xây dựng quy trình kết hợp 9.000 quỹ đạo tổng hợp và lịch trình huấn luyện 3 giai đoạn, đạt vị trí thứ ba tại vòng chung kết thế giới RoboSynChallenge.
- RobotDLSS ứng dụng mô hình khuếch tán một bước (one-step diffusion) để biến đổi hình ảnh mô phỏng thành ảnh thực tế chuẩn xác từng điểm ảnh với tốc độ 14.5 FPS trên một GPU H100.
- NablaEngine là công cụ vật lý GPU cho MuJoCo hỗ trợ vi phân chính xác động lực học tiếp xúc mềm (soft-contact), tăng tốc mô phỏng tiến 5 lần và tính lan truyền ngược cực nhanh.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô phỏng vật lý và chuyển giao Sim-to-Real cho robot (chi tiết)|Mô phỏng vật lý và chuyển giao Sim-to-Real cho robot — chi tiết]]

## Nguồn (3)
- [[2026-12-10_radar_SLA-TriMix_A_RoboSynChallenge_|SLA-TriMix: A RoboSynChallenge Technical Report]] · [link](https://arxiv.org/abs/2612.14281) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_RobotDLSS_Sim-to-Real_Renderin|RobotDLSS: Sim-to-Real Rendering from Reference Images]] · [link](https://arxiv.org/abs/2612.14021) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_NablaEngine_Efficient_Differen|NablaEngine: Efficient Differentiable Simulation with Exact Gradients of Convex Soft-Contact Dynamics for Robotics]] · [link](https://arxiv.org/abs/2612.14423) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung Mô phỏng Narcissus Đảo ngược Real-to-Sim Cho Robot]]
- [[Radar — Động lực học và điều khiển robot hình người]]
- [[Radar — Phối hợp đa robot và lập kế hoạch di chuyển]]
- [[Radar — Học máy tăng cường (RL) và mô phỏng robot học]]
- [[Radar — Mô phỏng và chuyển giao Sim-to-Real cho robot di chuyển]]