---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- RLVR
- ParetoPush
- SpireNet
- Fictitious Cross-Play
- Slay the Spire 2
- Multi-Agent RL
updated: '2026-12-23'
status: draft
source_count: 4
---

# Học tăng cường, tối ưu hóa đại lý tìm kiếm và game AI

> 🔬 Nghiên cứu · 4 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- SpireNet đạt tỷ lệ thắng trung bình 91.83% trên 6.000 trận đấu Ascension-10 trong game Slay the Spire 2 mà không cần tìm kiếm cây quyết định.
- ParetoPush tối ưu hóa agent tìm kiếm bằng cách phạt các lệnh gọi công cụ (tool calls) thực hiện sau điểm dừng có độ tin cậy cao nhất, giúp tăng độ chính xác và giảm chi phí tính toán.
- FXP* kết hợp cắt tỉa thống trị thực nghiệm và CMA (causal message aggregation) giúp tăng cường phối hợp đồng đội trong bóng đá robot đa tác thể.
- Nghiên cứu về RLVR chứng minh hạn chế của các phương pháp lấy mẫu refill cố định và đề xuất Stopped-Sum Estimator giúp kiểm soát chính xác mục tiêu tối ưu hóa hàm logit.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Học tăng cường, tối ưu hóa đại lý tìm kiếm và game AI (chi tiết)|Học tăng cường, tối ưu hóa đại lý tìm kiếm và game AI — chi tiết]]

## Nguồn (4)
- [[2026-12-10_radar_Which_Way_Does_the_Bias_Go_The|Which Way Does the Bias Go? The Implied Objectives of Reward-Dependent Sampling in RLVR]] · [link](https://arxiv.org/abs/2612.14065) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_ParetoPush_Expanding_the_Accur|ParetoPush: Expanding the Accuracy-Efficiency Frontier of Search Agents Beyond Their Natural Rollouts]] · [link](https://arxiv.org/abs/2612.14034) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Balanced_Population_Evolution_|Balanced Population Evolution for Coordinated Teamplay in Multi-Agent Robot Soccer]] · [link](https://arxiv.org/abs/2612.14348) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_SpireNet_Search-Free_Reinforce|SpireNet: Search-Free Reinforcement Learning across Six Characters in Slay the Spire 2]] · [link](https://arxiv.org/abs/2612.14299) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phương pháp học tăng cường và tự cải tiến cho Multi-Turn AI Agent]]
- [[Radar — Tối ưu hóa nhiều mục tiêu bằng học tăng cường PowerRL]]