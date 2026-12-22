---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-12-21'
---

# Mô phỏng và chuyển giao Sim-to-Real cho robot di chuyển — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô phỏng và chuyển giao Sim-to-Real cho robot di chuyển]] · 5 nguồn · 🗓 2026-12-09

## Tổng hợp đầy đủ

Việc đưa chính sách điều khiển từ môi trường mô phỏng ra thực tế ([[Radar — Mô phỏng và chuyển giao Sim-to-Real cho robot di chuyển|Sim-to-Real]]) đối với robot chân và bánh xe gặp nhiều rào cản do sai lệch động học và môi trường. Khung *[[Radar — Mô phỏng và chuyển giao Sim-to-Real cho robot di chuyển|SG-SR]]* giải quyết vấn đề xác minh an toàn pre-[[Radar — Công cụ Phát triển và Triển khai Ứng dụng|deployment]] bằng cách khuếch đại sự bất đồng giữa các đánh giá viên (critic ensemble) đối với các vùng động học chưa làm chủ, kết hợp kiểm định thống kê trên dữ liệu teleoperation chậm để ngăn ngừa rủi ro hỏng phần cứng.

Trong khi đó, *RoboRAS* cung cấp quy trình hiệu chỉnh khép kín từ cảm biến onboard đến tham số mô phỏng, khắc phục hiện tượng "sụp đổ phân bố" (posterior collapse) và nâng độ bao phủ tin cậy lên 93.3%. Đối với môi trường biến dạng phức tạp như cát, mô hình *NeSC* dự đoán lực cản tối đa của cát dựa trên độ cao địa hình và chuyển động foot, giúp chính sách chuyển giao zero-shot thành công lên bãi cát thực tế nghiêng tới 20 độ. Cuối cùng, khung *[[Radar — Mô phỏng và chuyển giao Sim-to-Real cho robot di chuyển|HU2NUT]]* kết hợp học học học bắt chước người và tín hiệu [[Radar — Xe tự hành và physical AI — dữ liệu tổng hợp, cảnh nguy hiểm, mô hình trên xe|LiDAR]] giúp robot [[Radar — Robot hình người (Humanoid) và Loco-manipulation|humanoid]] [[Radar — Điều khiển chuyển động và lập kế hoạch cho Robot hình người|Unitree G1]] bước đi tự nhiên qua địa hình gồ ghề chứa chướng ngại vật di động.

---

## Nguồn (5)
- [[2026-12-09_radar_Safety-Gated_Sim-to-Real_Pre-D|Safety-Gated Sim-to-Real: Pre-Deployment Verification of Policies]] · [link](https://arxiv.org/abs/2507.06111) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_RoboRAS_A_Unified_Calibration_|RoboRAS: A Unified Calibration and Domain Randomization System for Zero-Shot Sim-to-Real]] · [link](https://arxiv.org/abs/2612.12589) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Scalable_Simulation_of_Humanoi|Scalable Simulation of Humanoid Walking on Sand with Learned Contact]] · [link](https://arxiv.org/abs/2612.12146) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_HU2NUT_Human-Aware_Humanoid_Na|HU2NUT: Human-Aware Humanoid Navigation Over Uneven Terrain via Hierarchical Deep Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.12609) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Unified_SE3_Whole-Body_Traject|Unified SE(3) Whole-Body Trajectory Optimization and Command-Adjustable Agile Motion Imitation for Wheeled-Quadruped Robots]] · [link](https://arxiv.org/abs/2612.11864) · 📅 Wed, 09 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình hoá động học phần cứng và khớp chấp hành Sim2Real]]
- [[Radar — Rô-bốt xã hội và tương tác vật lý]]