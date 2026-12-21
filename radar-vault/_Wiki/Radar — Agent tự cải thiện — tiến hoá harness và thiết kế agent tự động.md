---
aliases:
- tự cải thiện đệ quy
- harness
- thiết kế agent
- tiến hoá
- CogArch
- SC2SE
- tự tiến hoá
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-18'
---

# Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động

> 🔬 Nghiên cứu · 6 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Tự sửa không có chấm điểm ngoài dễ thoái lui: GUARD dùng dẫn hướng regret để ổn định [[2026-11-21_radar_GUARD_Stabilizing_Recursive_Se|nguồn]]; evaluator video tự cải thiện khi không có [[Radar — Kiểm chứng, đánh giá và an toàn AI|verifier]] rõ như toán, code (EVA-RSI) [[2026-11-21_radar_EVA-RSI_Recursive_Self-Improve|nguồn]].
- Tránh overfit: tiến hoá harness cho coding agent phải chuyển giao được sang tác vụ mới (TransHarness) [[2026-11-28_radar_TransHarness_From_Benchmark_Ov|nguồn]].
- Tái tổ hợp di truyền có dẫn hướng bằng thực thi để thiết kế kiến trúc agent (GRAFT) [[2026-11-21_radar_GRAFT_Execution-Guided_Genetic|nguồn]].
- Tự cải thiện có giá: [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] lặp trên đáp án đúng có thể làm mất khả năng giải bài khác; CogArch thử các thành phần lấy cảm hứng từ cách người giải bài [[2026-12-03_radar_CogArch_An_Empirical_Study_of_|nguồn]].
- SC2SE tích kinh nghiệm tự sửa lỗi thành kỹ năng dùng lại khi giải toán [[2026-12-03_radar_From_Self-Correction_to_Self-E|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động (chi tiết)|Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động — chi tiết]]

## Nguồn (6)
- [[2026-12-03_radar_CogArch_An_Empirical_Study_of_|CogArch: An Empirical Study of Human-Inspired Components in a Self-Improving Language Model Team]] · [link](https://arxiv.org/abs/2612.02741) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_From_Self-Correction_to_Self-E|From Self-Correction to Self-Evolution: Agentic Test-Time Learning for Mathematical Reasoning]] · [link](https://arxiv.org/abs/2612.03069) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_TransHarness_From_Benchmark_Ov|TransHarness: From Benchmark Overfitting to Transferable Harness Evolution]] · [link](https://arxiv.org/abs/2611.33757) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_GUARD_Stabilizing_Recursive_Se|GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance]] · [link](https://arxiv.org/abs/2611.23476) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_GRAFT_Execution-Guided_Genetic|GRAFT: Execution-Guided Genetic Recombination for Agent Design]] · [link](https://arxiv.org/abs/2611.23509) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_EVA-RSI_Recursive_Self-Improve|EVA-RSI: Recursive Self-Improvement of Video Evaluators for Judging Temporal Quality]] · [link](https://arxiv.org/abs/2611.23890) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tự cải tiến Khứ hồi cho Agent AI (Agent RSI)]]
- [[Radar — Tự cải thiện, sửa lỗi mã nguồn và học từ thất bại của Agent]]