---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động]] · 6 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

4 bài arXiv về agent tự cải thiện [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]], evaluator và kiến trúc của chính mình.

- TransHarness: [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tiến hoá]] [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]] cho coding agent sao cho cải thiện chuyển giao được sang tác vụ mới, thay vì overfit benchmark dùng để [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tiến hoá]]. [[2026-11-28_radar_TransHarness_From_Benchmark_Ov|nguồn]]
- GUARD: ổn định [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tự cải thiện đệ quy]] bằng dẫn hướng regret — agent tự sửa [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]] (prompt, skill, luật tool, bộ nhớ) từ kinh nghiệm mà không có chấm điểm ngoài thường bị thoái lui. [[2026-11-21_radar_GUARD_Stabilizing_Recursive_Se|nguồn]]
- GRAFT: tái tổ hợp di truyền có dẫn hướng bằng thực thi để tự động thiết kế kiến trúc agent (phân rã nhiệm vụ, phối hợp mô hình, kiểm chứng). [[2026-11-21_radar_GRAFT_Execution-Guided_Genetic|nguồn]]
- EVA-RSI: [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tự cải thiện đệ quy]] cho bộ đánh giá video về chất lượng theo thời gian — evaluator hiện bỏ sót lỗi chuyển động, khác toán/code là nơi có [[Radar — Kiểm chứng, đánh giá và an toàn AI|verifier]] rõ ràng. [[2026-11-21_radar_EVA-RSI_Recursive_Self-Improve|nguồn]]

**🔄 Bổ sung 2026-12-04:**
2 bài arXiv (3/12) về mô hình và agent tự cải thiện.

- [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|CogArch]]: nhóm [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|mô hình nhỏ]] mô phỏng cách người giải bài; [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] lặp trên đáp án đúng có thể giỏi bài này nhưng mất khả năng giải bài khác [[2026-12-03_radar_CogArch_An_Empirical_Study_of_|nguồn]]
- [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|SC2SE]]: tích kinh nghiệm tự sửa lỗi thành kỹ năng dùng lại để agent [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tự tiến hoá]] lúc giải toán [[2026-12-03_radar_From_Self-Correction_to_Self-E|nguồn]]

## Nguồn (6)
- [[2026-12-03_radar_CogArch_An_Empirical_Study_of_|CogArch: An Empirical Study of Human-Inspired Components in a Self-Improving Language Model Team]] · [link](https://arxiv.org/abs/2612.02741) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_From_Self-Correction_to_Self-E|From Self-Correction to Self-Evolution: Agentic Test-Time Learning for Mathematical Reasoning]] · [link](https://arxiv.org/abs/2612.03069) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_TransHarness_From_Benchmark_Ov|TransHarness: From Benchmark Overfitting to Transferable Harness Evolution]] · [link](https://arxiv.org/abs/2611.33757) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_GUARD_Stabilizing_Recursive_Se|GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance]] · [link](https://arxiv.org/abs/2611.23476) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_GRAFT_Execution-Guided_Genetic|GRAFT: Execution-Guided Genetic Recombination for Agent Design]] · [link](https://arxiv.org/abs/2611.23509) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_EVA-RSI_Recursive_Self-Improve|EVA-RSI: Recursive Self-Improvement of Video Evaluators for Judging Temporal Quality]] · [link](https://arxiv.org/abs/2611.23890) · 📅 Fri, 20 Nov 2026 00:00:00 -0500