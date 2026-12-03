---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["agentic RL", "reward hacking", "text-to-SQL", "tool use", "on-policy"]
updated: 2026-12-03
status: draft
source_count: 7
---

# Huấn luyện agent bằng học tăng cường — phần thưởng, dữ liệu SFT, thời gian thực

> 🔬 Nghiên cứu · 7 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- Phần thưởng dễ bị lách: RL text-to-SQL thưởng theo một CSDL bị 'hack' — đề xuất chạy thêm trên bản sao CSDL ẩn [[2026-11-28_radar_Single-Database_Rewards_Are_Ha|nguồn]]; ~1/4 khẳng định trong câu trả lời mẫu của nhân viên CSKH thiếu căn cứ, nên thưởng theo từng khẳng định [[2026-11-28_radar_Learning_from_Unreliable_Opera|nguồn]].
- Dữ liệu SFT ảnh hưởng RL sau đó: lập luận trước khi gọi tool giúp giữ kỹ năng dùng tool [[2026-11-27_radar_PRIOR_Pre-Call_Reasoning_in_SF|nguồn]]; tách năng lực nhiệm vụ khỏi năng lực dùng harness [[2026-11-27_radar_Learning_What_vs_Learning_How_|nguồn]].
- Bổ sung cho RL: tinh chỉnh 'bằng lời' lúc chạy (vSFT) [[2026-11-28_radar_vSFT_Learning_to_Verbally_Tune|nguồn]]; phân bổ ngân sách rollout công bằng (FEAST) [[2026-11-27_radar_FEAST_Fair_and_Efficient_Adapt|nguồn]].
- Thế giới thật không đứng chờ agent: học suy luận thời gian thực [[2026-11-28_radar_Learning_to_Reason_in_Real-Tim|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Huấn luyện agent bằng học tăng cường — phần thưởng, dữ liệu SFT, thời gian thực (chi tiết)|Huấn luyện agent bằng học tăng cường — phần thưởng, dữ liệu SFT, thời gian thực — chi tiết]]

## Nguồn (7)
- [[2026-11-28_radar_vSFT_Learning_to_Verbally_Tune|vSFT: Learning to Verbally Tune Agents at Test Time]] · [link](https://arxiv.org/abs/2611.34440) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Single-Database_Rewards_Are_Ha|Single-Database Rewards Are Hackable: Counterfactual Execution for Trustworthy Text-to-SQL RL]] · [link](https://arxiv.org/abs/2611.34363) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Learning_to_Reason_in_Real-Tim|Learning to Reason in Real-Time]] · [link](https://arxiv.org/abs/2611.33513) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Learning_from_Unreliable_Opera|Learning from Unreliable Operator References: Claim-Level Rewards for Customer Support Agents]] · [link](https://arxiv.org/abs/2611.34341) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_PRIOR_Pre-Call_Reasoning_in_SF|PRIOR: Pre-Call Reasoning in SFT and Its Influence on Tool-Use Retention under RL]] · [link](https://arxiv.org/abs/2611.33648) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Learning_What_vs_Learning_How_|Learning What vs. Learning How: Decomposing Task and Interface Competence in Agentic Training]] · [link](https://arxiv.org/abs/2611.31427) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_FEAST_Fair_and_Efficient_Adapt|FEAST: Fair and Efficient Adaptive Sampling for Task-Free On-Policy Learning]] · [link](https://arxiv.org/abs/2611.33827) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
