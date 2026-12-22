---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- Humanoid Robot
- MimicPhys
- TD-MD
- Motion Capture
- Kinodynamic Planning
- Unitree G1
updated: '2026-12-22'
status: draft
source_count: 2
---

# Điều khiển chuyển động và lập kế hoạch cho Robot hình người

> 📄 Thông tin · 2 nguồn · 🗓 🆕 Mới 2026-12-09

## Điểm chính

- MimicPhys kết hợp mô hình thế giới có thể vi phân (differentiable world model) để tối ưu hóa mô hình bắt chước chuyển động video cho robot hình người, giảm 6,1% lỗi vị trí liên kết.
- Mô hình TD-MD sử dụng học Temporal-Difference steering một kinematic world model nhỏ gọn (F²OMO) giúp giảm 20 lần độ trễ so với Ardy.
- Mô hình F²OMO đạt kích thước chỉ bằng 1/5 so với các hệ thống lập kế hoạch SOTA nhưng vẫn đảm bảo độ chính xác chuyển động tương đương.
- Robot Unitree G1 mô phỏng đạt tỉ lệ tới đích 94,6% trong phạm vi 10 cm và 10° trên mặt phẳng khi áp dụng TD-MD.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Điều khiển chuyển động và lập kế hoạch cho Robot hình người (chi tiết)|Điều khiển chuyển động và lập kế hoạch cho Robot hình người — chi tiết]]

## Nguồn (2)
- [[2026-12-09_radar_MimicPhys_Execution-Aware_Vide|MimicPhys: Execution-Aware Video Motion Capture for Humanoids with a Differentiable World Model]] · [link](https://arxiv.org/abs/2612.12622) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Kinodynamic_Motion_Diffusion_v|Kinodynamic Motion Diffusion via Temporal-Difference Learning]] · [link](https://arxiv.org/abs/2612.12040) · 📅 Wed, 09 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Robot hình người (Humanoid) và Loco-manipulation]]
- [[Radar — Động lực học và điều khiển robot hình người]]
- [[Radar — Điều khiển chuyển động và tự điều chỉnh cho Robot hình người]]
- [[Radar — Robot thao tác và lập kế hoạch vật lý dựa trên mô hình VLA]]
- [[Radar — Thiết bị và giải pháp điều khiển robot chuyên dụng]]
- [[Radar — Điều khiển Robot và Mô phỏng chuyển động]]
- [[Radar — Mô phỏng và chuyển giao Sim-to-Real cho robot di chuyển]]