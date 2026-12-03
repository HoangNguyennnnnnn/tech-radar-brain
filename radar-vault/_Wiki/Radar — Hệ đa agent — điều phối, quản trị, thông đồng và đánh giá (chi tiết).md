---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-03
status: draft
source_count: 7
---

# Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá]] · 7 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Một tin và 6 bài arXiv về hệ nhiều agent LLM phối hợp.

- WeaveMX: điều phối hệ đa agent có cấu trúc không cần viết code để sinh tài sản số nhiều phần — dung hoà giữa đồ thị trạng thái nặng kỹ thuật và harness mở khó kiểm soát. [[2026-12-01_radar_WeaveMX_Zero-Code_Orchestratio|nguồn]]
- PROVE: các agent LLM kiểm tra lẫn nhau lâu dần 'thông đồng' (chấp nhận việc thiếu bằng chứng); giảm bằng RL từ bằng chứng đã xác minh. [[2026-11-28_radar_PROVE_Mitigating_Long-Horizon_|nguồn]]
- Cấu trúc quản trị tối giản cho hệ agent tự trị: phân bổ công bằng, chống thao túng chiến lược, ghép đa tầng — 'agent nào được phép hành động' là câu hỏi nền trước cả thực thi đúng. [[2026-11-27_radar_Irreducible_Governance_Structu|nguồn]]
- CypherMAS: benchmark độ tin cậy định tuyến tin nhắn và gọi tool trong hệ đa agent LLM, tách riêng khỏi độ khó của tác vụ mở. [[2026-11-27_radar_CypherMAS_Benchmarking_Routing|nguồn]]
- Agent cấp trên có làm đúng việc? Đo 'toàn vẹn vai trò' khi agent cấp cao biến báo cáo của subagent thành câu trả lời cuối trong hệ đa agent. [[2026-11-24_radar_Do_Senior_Agents_Do_Their_Job_|nguồn]]
- HEDGE: bộ nhớ siêu đồ thị có cổng giúp tranh luận đa agent mở rộng được, giữ và tìm lại lập luận qua nhiều vòng. [[2026-11-21_radar_HEDGE_Gated_Hypergraph_Memory_|nguồn]]
- Hugging Face mở loạt bài 'Swarms, Flocks, Gangs': cách xây, huấn luyện và đánh giá hệ đa agent — phần 1 về swarm và huấn luyện agent giao tiếp với nhau. [[2026-11-27_radar_Swarms_Flocks_Gangs_How_to_bui|nguồn]]

## Nguồn (7)
- [[2026-12-01_radar_WeaveMX_Zero-Code_Orchestratio|WeaveMX: Zero-Code Orchestration of Structured Multi-Agent Systems for Asset Generation]] · [link](https://arxiv.org/abs/2611.35783) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_PROVE_Mitigating_Long-Horizon_|PROVE: Mitigating Long-Horizon LLM Collusion with Reinforcement Learning from Verified Evidence]] · [link](https://arxiv.org/abs/2611.34215) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Irreducible_Governance_Structu|Irreducible Governance Structure for Autonomous Agent Systems: Fair Allocation, Strategy-Proofness, and Multi-Scale Composition]] · [link](https://arxiv.org/abs/2611.31284) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_CypherMAS_Benchmarking_Routing|CypherMAS: Benchmarking Routing Reliability in LLM-Based Multi-Agent Systems]] · [link](https://arxiv.org/abs/2611.33242) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Do_Senior_Agents_Do_Their_Job_|Do Senior Agents Do Their Job? Measuring Role Integrity in How LLM Agents Use Subordinate Material]] · [link](https://arxiv.org/abs/2611.27139) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_HEDGE_Gated_Hypergraph_Memory_|HEDGE: Gated Hypergraph Memory for Scalable Multi-Agent Debate]] · [link](https://arxiv.org/abs/2610.38902) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Swarms_Flocks_Gangs_How_to_bui|Swarms, Flocks, Gangs: How to build, train, and evaluate multi-agent systems]] · [link](https://huggingface.co/blog/training-swarms) · 📅 Thu, 26 Nov 2026 00:00:00 GMT
