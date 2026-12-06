---
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá]] · 10 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Một tin và 6 bài arXiv về hệ nhiều agent LLM phối hợp.

- WeaveMX: điều phối hệ đa agent có cấu trúc không cần viết code để sinh tài sản số nhiều phần — dung hoà giữa đồ thị trạng thái nặng kỹ thuật và [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]] mở khó kiểm soát. [[2026-12-01_radar_WeaveMX_Zero-Code_Orchestratio|nguồn]]
- PROVE: các agent LLM kiểm tra lẫn nhau lâu dần '[[Radar — Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá|thông đồng]]' (chấp nhận việc thiếu bằng chứng); giảm bằng RL từ bằng chứng đã xác minh. [[2026-11-28_radar_PROVE_Mitigating_Long-Horizon_|nguồn]]
- Cấu trúc quản trị tối giản cho hệ agent tự trị: phân bổ [[Radar — Nghiên cứu An toàn, Bảo mật, Công bằng & Xác thực AI (AI Safety, Security, Fairn|công bằng]], chống thao túng chiến lược, ghép đa tầng — 'agent nào được phép hành động' là câu hỏi nền trước cả thực thi đúng. [[2026-11-27_radar_Irreducible_Governance_Structu|nguồn]]
- CypherMAS: benchmark độ tin cậy định tuyến tin nhắn và gọi tool trong hệ đa agent LLM, tách riêng khỏi độ khó của tác vụ mở. [[2026-11-27_radar_CypherMAS_Benchmarking_Routing|nguồn]]
- Agent cấp trên có làm đúng việc? Đo 'toàn vẹn vai trò' khi agent cấp cao biến báo cáo của subagent thành câu trả lời cuối trong hệ đa agent. [[2026-11-24_radar_Do_Senior_Agents_Do_Their_Job_|nguồn]]
- HEDGE: bộ nhớ siêu đồ thị có cổng giúp tranh luận đa agent mở rộng được, giữ và tìm lại lập luận qua nhiều vòng. [[2026-11-21_radar_HEDGE_Gated_Hypergraph_Memory_|nguồn]]
- [[Hugging Face]] mở loạt bài 'Swarms, Flocks, Gangs': cách xây, huấn luyện và đánh giá hệ đa agent — phần 1 về [[Radar — Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá|swarm]] và huấn luyện agent giao tiếp với nhau. [[2026-11-27_radar_Swarms_Flocks_Gangs_How_to_bui|nguồn]]

**🔄 Bổ sung 2026-12-04:**
3 bài arXiv (3/12) về cách các agent tranh luận, thiết kế workflow và giao tiếp với nhau.

- DISSENT: trong tranh luận nhiều agent, xu nịnh và a dua có thể dập ý kiến trái chiều hữu ích và kéo agent về đa số sai; bài điều khiển quá trình dựa trên bằng chứng để giữ bất đồng có ích [[2026-12-03_radar_DISSENT_Breaking_False_Consens|nguồn]]
- [[Radar — Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá|ReMAS]]: tìm thiết kế workflow đa agent tái dùng được giữa nhiều tình huống, giảm chi phí token thực thi khi tìm kiếm [[2026-12-03_radar_ReMAS_Cross-Scenario_Reusable_|nguồn]]
- [[Radar — Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá|PreLat]]: các mô hình khác họ trao đổi trạng thái prefill như thông điệp ẩn thay vì văn bản, khỏi giải mã từng token [[2026-12-03_radar_PreLat_Prefill_States_as_Laten|nguồn]]

## Nguồn (10)
- [[2026-12-03_radar_DISSENT_Breaking_False_Consens|DISSENT: Breaking False Consensus in Multi-Agent Debate via Evidence-Grounded Adaptive Control]] · [link](https://arxiv.org/abs/2612.03780) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_ReMAS_Cross-Scenario_Reusable_|ReMAS: Cross-Scenario Reusable Workflow Design for Multi-Agent Systems]] · [link](https://arxiv.org/abs/2612.03298) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_PreLat_Prefill_States_as_Laten|PreLat: Prefill States as Latent Messages Between Model Families]] · [link](https://arxiv.org/abs/2612.02983) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_WeaveMX_Zero-Code_Orchestratio|WeaveMX: Zero-Code Orchestration of Structured Multi-Agent Systems for Asset Generation]] · [link](https://arxiv.org/abs/2611.35783) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_PROVE_Mitigating_Long-Horizon_|PROVE: Mitigating Long-Horizon LLM Collusion with Reinforcement Learning from Verified Evidence]] · [link](https://arxiv.org/abs/2611.34215) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Irreducible_Governance_Structu|Irreducible Governance Structure for Autonomous Agent Systems: Fair Allocation, Strategy-Proofness, and Multi-Scale Composition]] · [link](https://arxiv.org/abs/2611.31284) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_CypherMAS_Benchmarking_Routing|CypherMAS: Benchmarking Routing Reliability in LLM-Based Multi-Agent Systems]] · [link](https://arxiv.org/abs/2611.33242) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Do_Senior_Agents_Do_Their_Job_|Do Senior Agents Do Their Job? Measuring Role Integrity in How LLM Agents Use Subordinate Material]] · [link](https://arxiv.org/abs/2611.27139) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_HEDGE_Gated_Hypergraph_Memory_|HEDGE: Gated Hypergraph Memory for Scalable Multi-Agent Debate]] · [link](https://arxiv.org/abs/2610.38902) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Swarms_Flocks_Gangs_How_to_bui|Swarms, Flocks, Gangs: How to build, train, and evaluate multi-agent systems]] · [link](https://huggingface.co/blog/training-swarms) · 📅 Thu, 26 Nov 2026 00:00:00 GMT