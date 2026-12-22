---
aliases:
- Sim-to-Real
- RoboRAS
- SG-SR
- NeSC
- HU2NUT
- SE(3) Trajectory Optimization
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-21'
---

# Mô phỏng và chuyển giao Sim-to-Real cho robot di chuyển

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🆕 Mới 2026-12-09

## Điểm chính

- SG-SR ([[Radar — Đánh giá an toàn và Jailbreak AI|Safety]]-Gated [[Radar — Mô phỏng vật lý và chuyển giao Sim-to-Real cho robot|Sim-to-Real]]) phát hiện lỗi thiết lập [[Radar — Agent tìm kiếm và deep research — huấn luyện, đánh giá, đa phương thức|môi trường mô phỏng]] hoàn toàn trong môi trường virtual trước khi triển khai policy lên phần cứng thực tế.
- Hệ thống RoboRAS kết hợp hiệu chỉnh R2S2R và phân bố Domain Randomization (DR) giúp giảm lỗi chiếu lại đến 84% và đạt tỷ lệ chuyển giao 88%.
- NeSC (Neural Sand Contact) thay thế mô phỏng hạt phức tạp bằng surrogate vật lý learned, giúp robot humanoid di chuyển trên cát thực tế zero-shot mà không bị ngã.
- HU2NUT ứng dụng học máy tăng cường sâu phân cấp (H-DRL) cho phép robot [[Radar — Robot hình người (Humanoid) và Loco-manipulation|humanoid]] di chuyển qua địa hình gồ ghề có đông người qua lại.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô phỏng và chuyển giao Sim-to-Real cho robot di chuyển (chi tiết)|Mô phỏng và chuyển giao Sim-to-Real cho robot di chuyển — chi tiết]]

## Nguồn (5)
- [[2026-12-09_radar_Safety-Gated_Sim-to-Real_Pre-D|Safety-Gated Sim-to-Real: Pre-Deployment Verification of Policies]] · [link](https://arxiv.org/abs/2507.06111) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_RoboRAS_A_Unified_Calibration_|RoboRAS: A Unified Calibration and Domain Randomization System for Zero-Shot Sim-to-Real]] · [link](https://arxiv.org/abs/2612.12589) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Scalable_Simulation_of_Humanoi|Scalable Simulation of Humanoid Walking on Sand with Learned Contact]] · [link](https://arxiv.org/abs/2612.12146) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_HU2NUT_Human-Aware_Humanoid_Na|HU2NUT: Human-Aware Humanoid Navigation Over Uneven Terrain via Hierarchical Deep Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.12609) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Unified_SE3_Whole-Body_Traject|Unified SE(3) Whole-Body Trajectory Optimization and Command-Adjustable Agile Motion Imitation for Wheeled-Quadruped Robots]] · [link](https://arxiv.org/abs/2612.11864) · 📅 Wed, 09 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình hoá động học phần cứng và khớp chấp hành Sim2Real]]
- [[Radar — Huấn luyện robot trong môi trường mô phỏng và chuyển giao Sim-to-Real]]
- [[Radar — Mô phỏng vật lý và chuyển giao Sim-to-Real cho robot]]
- [[Radar — Rô-bốt xã hội và tương tác vật lý]]
- [[Radar — Xe tự hành và Mô phỏng Giao thông thông minh]]
- [[Radar — Điều khiển chuyển động và lập kế hoạch cho Robot hình người]]