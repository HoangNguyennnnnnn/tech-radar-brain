---
type: note
aliases:
- Agent-Centric Flow
- Neural CBF
- Waymo Sim Agents
- Argonaut
- Path-Tracking
- Argoverse 2
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
updated: '2026-12-31'
---

# Giả lập môi trường và đánh giá an toàn xe tự hành

> 📈 Xu hướng · 4 nguồn · 🗓 🆕 Mới 2026-12-21

## Điểm chính

- Mô hình Agent-Centric Flow (ACF) và kỹ thuật Future-Replacement (FR) cải thiện vượt bậc độ chân thực trong giả lập [[Radar — Nghiên cứu AI- Ứng dụng Khoa học, Năng lượng & Giao thông|giao thông]] đóng (closed-loop).
- Kết hợp hàm Neural [[Radar — Robot điều khiển và Điều hướng tự hành|Control Barrier Functions]] (CBF) với quantile regression giúp lọc an toàn cho chính sách học bắt chước (IL) mà vẫn giữ được hành vi tự nhiên.
- Đánh giá 10 bộ điều khiển bám đường ngang cho thấy tỷ lệ hoàn thành hành trình phụ thuộc lớn vào loại xe (pickup đạt 60.5%, xe thể thao đạt 95.0%).
- Khung Argonaut ứng dụng LLM/VLM khai phá kịch bản đa thức (scenario mining) đứng đầu cuộc thi Argoverse 2 CVPR 2026.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Giả lập môi trường và đánh giá an toàn xe tự hành (chi tiết)|Giả lập môi trường và đánh giá an toàn xe tự hành — chi tiết]]

## Nguồn (4)
- [[2026-12-19_radar_Agent-Centric_Scene_Initializa|Agent-Centric Scene Initialization and Future-Replacement Policy Optimization for Realistic Traffic Simulation]] · [link](https://arxiv.org/abs/2612.28604) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Distributional_Safety_for_Auto|Distributional Safety for Autonomous Driving via Neural Control Barrier Functions]] · [link](https://arxiv.org/abs/2612.23407) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Cross-Vehicle_Benchmarking_of_|Cross-Vehicle Benchmarking of Lateral Path-Tracking Controllers for Autonomous Driving: Tracking Accuracy, Steering Oscillation, and Computational Feasibility]] · [link](https://arxiv.org/abs/2612.24035) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Argonaut_Evidence-Aware_Multim|Argonaut: Evidence-Aware Multimodal Scenario Mining for Autonomous Driving]] · [link](https://arxiv.org/abs/2612.23374) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tác nhân AI (AI Agents) và Tự động hóa quy trình]]
- [[Radar — Điều hướng và Tác nhân tự hành (Navigation & Agents)]]
- [[Radar — Mô hình dự báo và điều khiển xe tự hành]]
- [[Radar — Mô hình AI Tự lái và Lập bản đồ Xe tự hành]]
- [[Radar — Xe tự hành và Mô phỏng Giao thông thông minh]]