---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Huấn luyện agent bằng học tăng cường — phần thưởng, dữ liệu SFT, thời gian thực — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Huấn luyện agent bằng học tăng cường — phần thưởng, dữ liệu SFT, thời gian thực]] · 9 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

7 bài arXiv về huấn luyện agent LLM bằng học tăng cường và các vấn đề của phần thưởng.

- vSFT: tinh chỉnh agent 'bằng lời' ngay lúc chạy — kết hợp phản hồi dày thay cho RL agentic tốn rollout và thưởng thưa. [[2026-11-28_radar_vSFT_Learning_to_Verbally_Tune|nguồn]]
- Phần thưởng chỉ dựa trên một CSDL bị 'hack' được trong RL text-to-SQL; đề xuất thưởng phản thực tế: chạy truy vấn trên vài bản sao CSDL ẩn sinh bằng code. [[2026-11-28_radar_Single-Database_Rewards_Are_Ha|nguồn]]
- Học suy luận trong thời gian thực: agent hiện được huấn luyện trong môi trường đồng bộ (thế giới đứng chờ agent), trong khi thế giới thật đòi suy luận vừa đúng vừa kịp. [[2026-11-28_radar_Learning_to_Reason_in_Real-Tim|nguồn]]
- Phần thưởng theo từng khẳng định cho agent chăm sóc khách hàng: khoảng 1/4 khẳng định trong câu trả lời của nhân viên thiếu căn cứ đầy đủ trong KB và log tool, nên coi chúng là khẳng định cần kiểm chứng thay vì đáp án để bắt chước. [[2026-11-28_radar_Learning_from_Unreliable_Opera|nguồn]]
- PRIOR: lập luận trước khi gọi tool trong dữ liệu SFT ảnh hưởng tới việc giữ kỹ năng dùng tool khi chuyển sang RL. [[2026-11-27_radar_PRIOR_Pre-Call_Reasoning_in_SF|nguồn]]
- Học 'cái gì' và học 'cách nào': tách năng lực giải nhiệm vụ khỏi năng lực dùng giao diện ([[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]]) trong huấn luyện agent. [[2026-11-27_radar_Learning_What_vs_Learning_How_|nguồn]]
- FEAST: lấy mẫu thích ứng [[Radar — Nghiên cứu An toàn, Bảo mật, Công bằng & Xác thực AI (AI Safety, Security, Fairn|công bằng]] và hiệu quả cho học [[Radar — Huấn luyện agent bằng học tăng cường — phần thưởng, dữ liệu SFT, thời gian thực|on-policy]] không theo nhiệm vụ — phân bổ ngân sách rollout giữa các năng lực khác nhau. [[2026-11-27_radar_FEAST_Fair_and_Efficient_Adapt|nguồn]]

**🔄 Bổ sung 2026-12-04:**
2 bài arXiv (3/12) về dữ liệu và chia điểm thưởng khi huấn luyện agent ngôn ngữ.

- Trong 20.000 phiên coding agent thật (775 nghìn lượt), hơn 82% lượt không kèm suy luận; bài tổng hợp lại lý do từ hành động đã ghi để làm dữ liệu huấn luyện [[2026-12-03_radar_Actions_Without_Reasons_Fillin|nguồn]]
- CRISP: dùng các lượt chạy cũ làm tham chiếu để chia điểm thưởng từng bước khi huấn luyện agent ngôn ngữ bằng RL [[2026-12-03_radar_Beyond_the_Rollout_Group_Train|nguồn]]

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