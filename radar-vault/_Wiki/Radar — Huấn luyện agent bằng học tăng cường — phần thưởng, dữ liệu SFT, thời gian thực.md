---
aliases:
- agentic RL
- reward hacking
- text-to-SQL
- tool use
- on-policy
- CRISP
- dữ liệu quỹ đạo
- coding agent
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-04
---

# Huấn luyện agent bằng học tăng cường — phần thưởng, dữ liệu SFT, thời gian thực

> 🔬 Nghiên cứu · 9 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Phần thưởng dễ bị lách: RL [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|text-to-SQL]] thưởng theo một CSDL bị 'hack' — đề xuất chạy thêm trên bản sao CSDL ẩn [[2026-11-28_radar_Single-Database_Rewards_Are_Ha|nguồn]]; ~1/4 khẳng định trong câu trả lời mẫu của nhân viên CSKH thiếu căn cứ, nên thưởng theo từng khẳng định [[2026-11-28_radar_Learning_from_Unreliable_Opera|nguồn]].
- Dữ liệu SFT ảnh hưởng RL sau đó: lập luận trước khi gọi tool giúp giữ kỹ năng dùng tool [[2026-11-27_radar_PRIOR_Pre-Call_Reasoning_in_SF|nguồn]]; tách năng lực nhiệm vụ khỏi năng lực dùng [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]] [[2026-11-27_radar_Learning_What_vs_Learning_How_|nguồn]].
- Bổ sung cho RL: tinh chỉnh 'bằng lời' lúc chạy (vSFT) [[2026-11-28_radar_vSFT_Learning_to_Verbally_Tune|nguồn]]; phân bổ ngân sách rollout [[Radar — Nghiên cứu An toàn, Bảo mật, Công bằng & Xác thực AI (AI Safety, Security, Fairn|công bằng]] (FEAST) [[2026-11-27_radar_FEAST_Fair_and_Efficient_Adapt|nguồn]].
- Thế giới thật không đứng chờ agent: học [[Radar — Tối ưu hóa suy luận thời gian thực 60 Hz cho mô hình robot pi_0.5|suy luận thời gian thực]] [[2026-11-28_radar_Learning_to_Reason_in_Real-Tim|nguồn]].
- Trong 20.000 phiên coding agent thật, hơn 82% lượt không kèm suy luận; tổng hợp lại lý do từ hành động để làm dữ liệu huấn luyện [[2026-12-03_radar_Actions_Without_Reasons_Fillin|nguồn]].
- [[Radar — AI Đa phương tiện & Thị giác Máy tính|CRISP]] dùng các lượt chạy cũ làm tham chiếu để chia điểm thưởng từng bước [[2026-12-03_radar_Beyond_the_Rollout_Group_Train|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Huấn luyện agent bằng học tăng cường — phần thưởng, dữ liệu SFT, thời gian thực (chi tiết)|Huấn luyện agent bằng học tăng cường — phần thưởng, dữ liệu SFT, thời gian thực — chi tiết]]

## Nguồn (9)
- [[2026-12-03_radar_Actions_Without_Reasons_Fillin|Actions Without Reasons: Filling the Reasoning Gap in a Large-Scale Public Dataset of Real Coding-Agent Trajectories]] · [link](https://arxiv.org/abs/2612.02919) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Beyond_the_Rollout_Group_Train|Beyond the Rollout Group: Training Language Agents with Credit from Past Decisions]] · [link](https://arxiv.org/abs/2612.03272) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_vSFT_Learning_to_Verbally_Tune|vSFT: Learning to Verbally Tune Agents at Test Time]] · [link](https://arxiv.org/abs/2611.34440) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Single-Database_Rewards_Are_Ha|Single-Database Rewards Are Hackable: Counterfactual Execution for Trustworthy Text-to-SQL RL]] · [link](https://arxiv.org/abs/2611.34363) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Learning_to_Reason_in_Real-Tim|Learning to Reason in Real-Time]] · [link](https://arxiv.org/abs/2611.33513) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Learning_from_Unreliable_Opera|Learning from Unreliable Operator References: Claim-Level Rewards for Customer Support Agents]] · [link](https://arxiv.org/abs/2611.34341) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_PRIOR_Pre-Call_Reasoning_in_SF|PRIOR: Pre-Call Reasoning in SFT and Its Influence on Tool-Use Retention under RL]] · [link](https://arxiv.org/abs/2611.33648) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Learning_What_vs_Learning_How_|Learning What vs. Learning How: Decomposing Task and Interface Competence in Agentic Training]] · [link](https://arxiv.org/abs/2611.31427) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_FEAST_Fair_and_Efficient_Adapt|FEAST: Fair and Efficient Adaptive Sampling for Task-Free On-Policy Learning]] · [link](https://arxiv.org/abs/2611.33827) · 📅 Thu, 26 Nov 2026 00:00:00 -0500