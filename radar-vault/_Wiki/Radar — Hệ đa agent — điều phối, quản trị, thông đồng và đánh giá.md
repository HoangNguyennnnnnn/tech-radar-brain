---
aliases:
- multi-agent
- swarm
- điều phối agent
- quản trị agent
- thông đồng
- DISSENT
- đồng thuận giả
- ReMAS
- PreLat
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-04
---

# Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá

> 🔬 Nghiên cứu · 10 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Rủi ro trong hệ đa agent: agent kiểm tra lẫn nhau dần 'thông đồng' chấp nhận việc thiếu bằng chứng — giảm bằng RL từ bằng chứng xác minh (PROVE) [[2026-11-28_radar_PROVE_Mitigating_Long-Horizon_|nguồn]]; agent cấp trên không làm đúng vai trò khi dùng báo cáo của subagent [[2026-11-24_radar_Do_Senior_Agents_Do_Their_Job_|nguồn]].
- Quản trị: 'agent nào được phép hành động' là câu hỏi nền — phân bổ [[Radar — Nghiên cứu An toàn, Bảo mật, Công bằng & Xác thực AI (AI Safety, Security, Fairn|công bằng]], chống thao túng [[2026-11-27_radar_Irreducible_Governance_Structu|nguồn]].
- Hạ tầng và đánh giá: độ tin cậy định tuyến tin nhắn, gọi tool (CypherMAS) [[2026-11-27_radar_CypherMAS_Benchmarking_Routing|nguồn]]; bộ nhớ siêu đồ thị cho tranh luận nhiều vòng (HEDGE) [[2026-11-21_radar_HEDGE_Gated_Hypergraph_Memory_|nguồn]]; điều phối không cần code cho sinh tài sản số (WeaveMX) [[2026-12-01_radar_WeaveMX_Zero-Code_Orchestratio|nguồn]].
- [[Hugging Face]] mở loạt bài xây, huấn luyện, đánh giá swarm [[2026-11-27_radar_Swarms_Flocks_Gangs_How_to_bui|nguồn]].
- Tranh luận nhiều agent có thể ra đồng thuận giả do xu nịnh và a dua; DISSENT giữ bất đồng có ích bằng điều khiển dựa trên bằng chứng [[2026-12-03_radar_DISSENT_Breaking_False_Consens|nguồn]].
- Giảm chi phí: tìm workflow đa agent tái dùng được giữa nhiều tình huống (ReMAS) [[2026-12-03_radar_ReMAS_Cross-Scenario_Reusable_|nguồn]]; các mô hình khác họ trao đổi trạng thái prefill thay vì văn bản (PreLat) [[2026-12-03_radar_PreLat_Prefill_States_as_Laten|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá (chi tiết)|Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá — chi tiết]]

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