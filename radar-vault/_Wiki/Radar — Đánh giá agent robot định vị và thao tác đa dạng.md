---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
aliases:
- ATHENA
- CapabilityBench
- CurrentDojo
- SHAPE
- Embodied Agents
- Humanoid Control
updated: '2026-12-29'
status: draft
source_count: 4
---

# Đánh giá agent robot định vị và thao tác đa dạng

> 📈 Xu hướng · 4 nguồn · 🗓 🆕 Mới 2026-12-21

## Điểm chính

- ATHENA dựng khung agent không phụ thuộc tác vụ (task-agnostic), chỉ cấp cho VLM 2 nhóm công cụ (nhận thức và di chuyển), đạt 86.0% SR trên R2R-CE và triển khai thành công trên Unitree G1.
- CapabilityBench xây dựng môi trường LivingGrid mô phỏng cuộc sống gia đình kéo dài nhiều ngày để thử nghiệm bộ nhớ và khả năng thích ứng liên tục của agent.
- CurrentDojo đánh giá các LLM hàng đầu trên robot dạng người thực và bàn tay khéo léo (18 tác vụ, 4 nền tảng robot), chỉ ra sự chênh lệch lên tới 59 điểm giữa các mô hình.
- SHAPE tối ưu hóa việc lập kế hoạch phối hợp không đồng bộ cho nhóm đa robot không đồng nhất (heterogeneous multi-robot) thông qua đồ thị tác vụ chung.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Đánh giá agent robot định vị và thao tác đa dạng (chi tiết)|Đánh giá agent robot định vị và thao tác đa dạng — chi tiết]]

## Nguồn (4)
- [[2026-12-19_radar_ATHENA_A_Task-agnostic_Harness|ATHENA: A Task-agnostic Harness for Embodied Navigation Agents]] · [link](https://arxiv.org/abs/2612.27944) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_CapabilityBench_A_Persistent-L|CapabilityBench: A Persistent-Life Benchmark for Embodied Agent Capabilities]] · [link](https://arxiv.org/abs/2612.23203) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Tabletop_Benchmarks_Hide_the_G|Tabletop Benchmarks Hide the Gap: Evaluating Frontier LLMs on Real Humanoids and Dexterous Hands]] · [link](https://arxiv.org/abs/2612.19531) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_SHAPE_Scaling_Collaborative_Pl|SHAPE: Scaling Collaborative Planning in LLM-Powered Heterogeneous Multi-Robot Systems]] · [link](https://arxiv.org/abs/2612.19615) · 📅 Tue, 15 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Agent AI và Tự động hoá Quy trình Công việc]]
- [[Radar — Agent robot di động và định hướng trong môi trường không gian]]