---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- RIPPLE
- PATH-GRPO
- WitnessPlay
- Skill2Env
- Unsupervised RL
- RLVR
- Self-Play Mutation
updated: '2026-12-23'
status: draft
source_count: 4
---

# Phương pháp học tăng cường và tự cải tiến cho Multi-Turn AI Agent

> 🔬 Nghiên cứu · 4 nguồn · 🗓 🆕 Mới 2026-12-23

## Điểm chính

- RIPPLE giúp agent tự cải thiện trọng số không cần giám sát qua cơ chế 3 vai trò (Proposer, Solver, Judge), nâng tỷ lệ thành công trên ALFWorld từ 26,9% lên 92,5%.
- PATH-GRPO giải quyết vấn đề thiếu tín hiệu thưởng trong RL nhiều lượt (multi-turn) bằng cách chèn gợi ý từ giáo viên vào lượt khởi động lại phù hợp và tước bỏ gợi ý khi cập nhật mô hình.
- WitnessPlay thay thế các thẩm phán LLM bằng đột biến chương trình kiểm định (counterfactual program mutation), duy trì hiệu quả đánh giá lỗi chính xác trên 90% ở các quy tắc phức tạp.
- Skill2Env chuyển đổi 3.400 kỹ năng agent trên web thành 8.000 môi trường dòng lệnh thực thi được, giúp Qwen-3.8 27B tăng 9,0 điểm phần trăm trên Terminal-Bench 2.1 chỉ sau 150 bước RL.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp học tăng cường và tự cải tiến cho Multi-Turn AI Agent (chi tiết)|Phương pháp học tăng cường và tự cải tiến cho Multi-Turn AI Agent — chi tiết]]

## Nguồn (4)
- [[2026-12-23_radar_RIPPLE_Recursive_Parametric_Im|RIPPLE: Recursive Parametric Improvement by Proposing, Learning and Judging without Supervision]] · [link](https://arxiv.org/abs/2612.31742) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_PATH-GRPO_Placement-Aware_Teac|PATH-GRPO: Placement-Aware Teacher Hinting for Data-Scarce Multi-Turn Agents]] · [link](https://arxiv.org/abs/2612.32529) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_WitnessPlay_Autonomous_Counter|WitnessPlay: Autonomous Counterfactual Discovery Outperforms Frontier Judges in Reasoning RLVR]] · [link](https://arxiv.org/abs/2612.32032) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Skill2Env_Reinforcing_Agents_w|Skill2Env: Reinforcing Agents with Collective Skills]] · [link](https://arxiv.org/abs/2612.31936) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phương pháp tối ưu hóa và suy luận đa phương thức]]
- [[Radar — Học tăng cường, tối ưu hóa đại lý tìm kiếm và game AI]]