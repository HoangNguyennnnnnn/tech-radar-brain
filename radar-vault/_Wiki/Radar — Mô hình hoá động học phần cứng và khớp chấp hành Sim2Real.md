---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
aliases:
- DAS-Sim2Real
- Sys0.5
- Computed Torque Control
- Material Primitives
- Low-Stiffness SEA
updated: '2026-12-21'
status: draft
source_count: 4
---

# Mô hình hoá động học phần cứng và khớp chấp hành Sim2Real

> 📈 Xu hướng · 4 nguồn · 🗓 🆕 Mới 2026-12-21

## Điểm chính

- Khung DAS-Sim2Real giúp chuyển giao chính sách RL cho robot dùng khớp chấp hành đàn hồi chuỗi (SEA) độ cứng thấp, duy trì nhảy liên tục trên phần cứng thực.
- Phương pháp điều khiển mô-men xoắn tính toán (Computed Torque Control) không cần cảm biến lực bằng cách kết hợp động lực học hình học với mô hình chấp hành ẩn.
- Khung Sys0.5 đóng vai trò bộ thi hành cảm biến vận động (System 0.5) 319k tham số, xử lý độ trễ lệnh từ VLA/LLM (845ms) để tránh làm rơi vật thể.
- Thuật toán Material Primitives học mô hình Lagrangian điểm của vật thể mềm (thước thép, dải kim loại) từ video 15 giây, giảm 50% sai số dự báo chuyển động.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình hoá động học phần cứng và khớp chấp hành Sim2Real (chi tiết)|Mô hình hoá động học phần cứng và khớp chấp hành Sim2Real — chi tiết]]

## Nguồn (4)
- [[2026-12-19_radar_DAS-Sim2Real_A_Decoupled_Actua|DAS-Sim2Real: A Decoupled Actuator--Spring Sim2Real Framework for Reinforcement Learning with High-Reduction-Ratio, Low-Stiffness Series Elastic Actuators]] · [link](https://arxiv.org/abs/2612.28140) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Computed_Torque_Controls_Any_C|Computed Torque Controls Any Chain Through Implicit Force-Sensorless Actuation Models]] · [link](https://arxiv.org/abs/2612.23672) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Sys05_Decoupling_Action_Genera|Sys0.5: Decoupling Action Generation from Physical Execution for Dexterous Manipulation]] · [link](https://arxiv.org/abs/2612.19876) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Learning_Lagrangians_as_Transf|Learning Lagrangians as Transferable Material Primitives for Manipulating Flexible Objects]] · [link](https://arxiv.org/abs/2612.19535) · 📅 Tue, 15 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô phỏng vật lý và chuyển giao Sim-to-Real cho robot (chi tiết)]]
- [[Radar — Mô phỏng và chuyển giao Sim-to-Real cho robot di chuyển]]
- [[Radar — Mô phỏng và chuyển giao Sim-to-Real cho robot di chuyển (chi tiết)]]