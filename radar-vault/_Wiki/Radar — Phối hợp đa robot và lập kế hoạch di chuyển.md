---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Dubins Vehicles
- NetVLA
- MACMAT
- PPO
- Multi-Robot Coordination
updated: '2026-12-29'
status: draft
source_count: 4
---

# Phối hợp đa robot và lập kế hoạch di chuyển

> 🔬 Nghiên cứu · 4 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- Bộ lập kế hoạch bao phủ tăng tốc GPU cho xe Dubins tìm quỹ đạo nhanh hơn tới 428.1 lần so với baseline, giảm 52.1% chiều dài đường đi trên môi trường lõm.
- NetVLA tập trung suy luận nhóm trên máy chủ cạnh (edge server) qua biểu diễn cảnh 3D chung và phát sinh hành động cục bộ trên từng robot, đạt tỷ lệ thành công 80.9% trên RoboFactory.
- MACMAT ứng dụng MARL không cần bản đồ (mapless), phối hợp bất đồng bộ cho đội robot không đồng nhất bằng các macro-action tuyến đường egocentric.
- Phân tích PPO trong không gian hành động phân rã cho thấy mục tiêu tỉ lệ tập hợp con (component-subset-ratio / MTW) giúp ổn định quá trình tối ưu hóa khi số lượng thành phần hành động tăng lên tới 50.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phối hợp đa robot và lập kế hoạch di chuyển (chi tiết)|Phối hợp đa robot và lập kế hoạch di chuyển — chi tiết]]

## Nguồn (4)
- [[2026-12-15_radar_Tensorized_Anytime_Coverage_Pl|Tensorized Anytime Coverage Planning for Dubins Vehicles]] · [link](https://arxiv.org/abs/2612.17913) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_On_Action-Component_Subset_Rat|On Action-Component Subset Ratios in PPO for Factored Action Spaces]] · [link](https://arxiv.org/abs/2612.17781) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_NetVLA_Networked_Vision-Langua|NetVLA: Networked Vision-Language-Action Models for Coordinated Multi-Robot Manipulation]] · [link](https://arxiv.org/abs/2612.17748) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Mapless_Asynchronous_Coordinat|Mapless Asynchronous Coordination of Heterogeneous Robot Teams via Multi-Agent Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.17761) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Quy hoạch và Tối ưu Thao tác cho Robot]]
- [[Radar — Mô phỏng vật lý và chuyển giao Sim-to-Real cho robot]]