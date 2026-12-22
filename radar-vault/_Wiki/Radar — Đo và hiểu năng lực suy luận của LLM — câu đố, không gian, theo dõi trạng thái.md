---
type: note
aliases:
- suy luận LLM
- Puzzling-Bench
- theo dõi trạng thái
- địa không gian
- test-time
- chuỗi suy luận
- từ vựng đầu ra
- chữ số có nghĩa
- Math Reasoning
- MPO
source_count: 19
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-22'
---

# Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái

> 🔬 Nghiên cứu · 19 nguồn · 🗓 🔄 Cập nhật 2026-12-18

## Điểm chính

- Markov-Consistent Policy Optimization (MPO) giúp mô hình suy luận toán học giảm bớt sự ảnh hưởng từ các bản nháp sai (discarded drafts) nằm lại trong ngữ cảnh.
- Benchmark CE-Agree phát hiện các LLM gặp lỗi hòa hợp ngữ pháp (agreement) nghiêm trọng tại vị trí danh từ nhúng lồng nhau ngay cả khi tăng kích thước mô hình.
- Phân rã Likelihood cho thấy điểm xác suất của LLM pha trộn giữa định dạng (format), độ tự tin (confidence) và tri thức (knowledge) về hành vi con người.
- SkipStop cho phép mô hình tự chưng cất (self-distill) để tự quyết định có nên suy nghĩ hay không và dừng suy nghĩ đúng lúc mà không cần bộ kiểm chứng external [[Radar — Kiểm chứng, đánh giá và an toàn AI|verifier]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái (chi tiết)|Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái — chi tiết]]

## Nguồn (19)
- [[2026-12-18_radar_When_a_Wrong_Draft_Lingers_Mar|When a Wrong Draft Lingers: Markov-Consistent Policy Optimization for Math Reasoning]] · [link](https://arxiv.org/abs/2612.26098) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_When_Agreement_Breaks_How_LLMs|When Agreement Breaks: How LLMs Handle Competing Nouns in Center Embedding]] · [link](https://arxiv.org/abs/2612.25450) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_What_Is_in_a_Likelihood_Format|What Is in a Likelihood? Format, Confidence and Knowledge in Models of Human Behaviour]] · [link](https://arxiv.org/abs/2612.25787) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_SkipStop_Self-Distilling_Wheth|SkipStop: Self-Distilling Whether and How Long to Think without a Verifier]] · [link](https://arxiv.org/abs/2612.25461) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Chain-of-Thought_Breaks_at_Sma|Chain-of-Thought Breaks at Small Output Vocabularies While Direct Answers Survive]] · [link](https://arxiv.org/abs/2612.03969) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Too_Many_Digits_A_Test_of_Fals|Too Many Digits? A Test of False Precision in Language-Model Calculations]] · [link](https://arxiv.org/abs/2612.02818) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_Alphabet-Sequence_Analogical_R|Alphabet-Sequence Analogical Reasoning Across Large Language Models]] · [link](https://arxiv.org/abs/2611.35158) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_The_Missing_Root_Geometric_Ima|The Missing Root: Geometric Imagination Without Images in Large Language Models]] · [link](https://arxiv.org/abs/2611.33841) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Puzzling-Bench_Evaluating_Lang|Puzzling-Bench: Evaluating Language Models on 23,777 Human-Written Puzzles with Community-Verified Answers]] · [link](https://arxiv.org/abs/2611.34331) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Constraint-Aware_Test-Time_Sco|Constraint-Aware Test-Time Scoring for LLM and VLM Candidate Selection]] · [link](https://arxiv.org/abs/2611.33161) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_LimoBench_How_Street_Smart_Are|LimoBench: How Street Smart Are Large Language Models?]] · [link](https://arxiv.org/abs/2611.31682) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Extraneous_Cognitive_Load_in_L|Extraneous Cognitive Load in Large Language Models]] · [link](https://arxiv.org/abs/2611.33197) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Certify_What_You_Plant_Shortcu|Certify What You Plant: Shortcut-Free Proof Depth in Logical Reasoning Data]] · [link](https://arxiv.org/abs/2611.33303) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_When_Is_Program_Structure_Requ|When Is Program Structure Required? Certificate-Grounded Calibration of Program-Induction Difficulty]] · [link](https://arxiv.org/abs/2611.24975) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Test-Time_Symmetrization_Scali|Test-Time Symmetrization: Scaling Laws for Model-Agnostic Learning under Structure]] · [link](https://arxiv.org/abs/2611.24032) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Shortcuts_or_Memorisation_Revi|Shortcuts or Memorisation? Revisiting Data Corruption in Natural Language Understanding with Large Language Models]] · [link](https://arxiv.org/abs/2611.16843) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Partition_Prompt_Aggregate_Sta|Partition, Prompt, Aggregate: Statistical Self-Consistency in Language Models]] · [link](https://arxiv.org/abs/2607.15277) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Learning_to_Read_Events_for_Ex|Learning to Read Events for Exact State Tracking with Frozen Language Models]] · [link](https://arxiv.org/abs/2611.25211) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_A_minimal_probe_of_task_modeli|A minimal probe of task modeling in language models]] · [link](https://arxiv.org/abs/2605.02028) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa thời gian suy luận của LLM thông qua bài thi nhóm (Multi-Question]]
- [[Radar — Đánh giá khả năng suy luận vật lý của mô hình ngôn ngữ lớn]]
- [[Radar — Bộ Tiêu chí Đánh giá Trích dẫn ViOMuRe cho Tiếng Việt]]
- [[Radar — Nghiên cứu Tối ưu hóa, Căn chỉnh & Đánh giá LLM]]
- [[Radar — Thời hạn hiệu lực của các phát hiện thực nghiệm trên LLM]]