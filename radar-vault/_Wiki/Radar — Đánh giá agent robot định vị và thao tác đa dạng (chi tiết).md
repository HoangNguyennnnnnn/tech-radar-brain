---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2026-12-21
status: draft
source_count: 4
---

# Đánh giá agent robot định vị và thao tác đa dạng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đánh giá agent robot định vị và thao tác đa dạng]] · 4 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Các khung kiểm thử và điều phối Agent Robot (Embodied AI) đang chuyển hướng sang các tiêu chí thực tế hơn:
- **Hệ khung ATHENA tối giản:** Loại bỏ các mô-đun phức tạp, ATHENA để VLM tự quyết định khi nào cần nhận thức, di chuyển hay phát lệnh nguyên thủy. Thử nghiệm thực tế trên robot dạng người Unitree G1 khẳng định nhận thức (perception) mới là điểm nghẽn chính chứ không phải khả năng di chuyển.
- **Thử nghiệm sống thời gian dài (CapabilityBench):** Thay vì các kịch bản tĩnh, LivingGrid mô phỏng các hoạt động sinh hoạt gia đình diễn ra liên tục. Đánh giá các agent như SayPlan, ReAct cho thấy khả năng nhớ và thích ứng theo thời gian thực vẫn là thách thức lớn.
- **Benchmark robot thực (CurrentDojo):** Khác với các bài kiểm tra trên bàn (tabletop) vốn không tạo ra nhiều khác biệt giữa các LLM, các bài thi di chuyển địa hình, thao tác bàn tay khéo léo và điều khiển toàn thân trên CurrentDojo phân hóa rõ rệt năng lực của các mô hình (Astra đứng đầu trên mọi tác vụ humanoid).
- **Phối hợp đa robot (SHAPE):** SHAPE duy trì một đồ thị tác vụ chung tiến hóa theo thời gian, giúp các đội robot khác nhau về cấu hình (3, 9, 15 robot) chia sẻ công việc và giảm thiểu chi phí điều phối khi mở rộng quy mô.

---

## Nguồn (4)
- [[2026-12-19_radar_ATHENA_A_Task-agnostic_Harness|ATHENA: A Task-agnostic Harness for Embodied Navigation Agents]] · [link](https://arxiv.org/abs/2612.27944) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_CapabilityBench_A_Persistent-L|CapabilityBench: A Persistent-Life Benchmark for Embodied Agent Capabilities]] · [link](https://arxiv.org/abs/2612.23203) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Tabletop_Benchmarks_Hide_the_G|Tabletop Benchmarks Hide the Gap: Evaluating Frontier LLMs on Real Humanoids and Dexterous Hands]] · [link](https://arxiv.org/abs/2612.19531) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_SHAPE_Scaling_Collaborative_Pl|SHAPE: Scaling Collaborative Planning in LLM-Powered Heterogeneous Multi-Robot Systems]] · [link](https://arxiv.org/abs/2612.19615) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
