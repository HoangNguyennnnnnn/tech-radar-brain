---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-03
status: draft
source_count: 4
---

# Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động]] · 4 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

4 bài arXiv về agent tự cải thiện harness, evaluator và kiến trúc của chính mình.

- TransHarness: tiến hoá harness cho coding agent sao cho cải thiện chuyển giao được sang tác vụ mới, thay vì overfit benchmark dùng để tiến hoá. [[2026-11-28_radar_TransHarness_From_Benchmark_Ov|nguồn]]
- GUARD: ổn định tự cải thiện đệ quy bằng dẫn hướng regret — agent tự sửa harness (prompt, skill, luật tool, bộ nhớ) từ kinh nghiệm mà không có chấm điểm ngoài thường bị thoái lui. [[2026-11-21_radar_GUARD_Stabilizing_Recursive_Se|nguồn]]
- GRAFT: tái tổ hợp di truyền có dẫn hướng bằng thực thi để tự động thiết kế kiến trúc agent (phân rã nhiệm vụ, phối hợp mô hình, kiểm chứng). [[2026-11-21_radar_GRAFT_Execution-Guided_Genetic|nguồn]]
- EVA-RSI: tự cải thiện đệ quy cho bộ đánh giá video về chất lượng theo thời gian — evaluator hiện bỏ sót lỗi chuyển động, khác toán/code là nơi có verifier rõ ràng. [[2026-11-21_radar_EVA-RSI_Recursive_Self-Improve|nguồn]]

## Nguồn (4)
- [[2026-11-28_radar_TransHarness_From_Benchmark_Ov|TransHarness: From Benchmark Overfitting to Transferable Harness Evolution]] · [link](https://arxiv.org/abs/2611.33757) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_GUARD_Stabilizing_Recursive_Se|GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance]] · [link](https://arxiv.org/abs/2611.23476) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_GRAFT_Execution-Guided_Genetic|GRAFT: Execution-Guided Genetic Recombination for Agent Design]] · [link](https://arxiv.org/abs/2611.23509) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_EVA-RSI_Recursive_Self-Improve|EVA-RSI: Recursive Self-Improvement of Video Evaluators for Judging Temporal Quality]] · [link](https://arxiv.org/abs/2611.23890) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
