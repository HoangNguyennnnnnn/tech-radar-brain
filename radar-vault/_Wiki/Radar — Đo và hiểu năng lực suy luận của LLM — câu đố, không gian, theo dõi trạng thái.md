---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["suy luận LLM", "Puzzling-Bench", "theo dõi trạng thái", "địa không gian", "test-time", "chuỗi suy luận", "từ vựng đầu ra", "chữ số có nghĩa"]
updated: 2026-12-04
status: draft
source_count: 15
---

# Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái

> 🔬 Nghiên cứu · 15 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Benchmark mới: Puzzling-Bench 23.777 câu đố người viết, đáp án cộng đồng xác minh [[2026-11-28_radar_Puzzling-Bench_Evaluating_Lang|nguồn]]; LimoBench về địa không gian [[2026-11-27_radar_LimoBench_How_Street_Smart_Are|nguồn]]; suy luận tương tự trên bảng chữ cái xáo trộn với 5 mô hình tiên phong [[2026-12-01_radar_Alphabet-Sequence_Analogical_R|nguồn]].
- Độ khó thật của dữ liệu: chứng minh cài sẵn chỉ là cận trên độ khó [[2026-11-27_radar_Certify_What_You_Plant_Shortcu|nguồn]]; bài quy nạp chương trình mà một quy tắc đơn cũng giải được [[2026-11-21_radar_When_Is_Program_Structure_Requ|nguồn]]; làm hỏng dữ liệu để phân biệt đường tắt và ghi nhớ [[2026-11-21_radar_Shortcuts_or_Memorisation_Revi|nguồn]].
- Năng lực cho agent chạy dài: 'mô hình hoá nhiệm vụ' khi bước sau phụ thuộc mọi bước trước [[2026-11-21_radar_A_minimal_probe_of_task_modeli|nguồn]]; theo dõi trạng thái chính xác với LLM đóng băng và thanh ghi ngoài [[2026-11-21_radar_Learning_to_Read_Events_for_Ex|nguồn]].
- Cách trình bày và chấm: 'tải nhận thức ngoại lai' làm đổi hiệu năng như ở người [[2026-11-27_radar_Extraneous_Cognitive_Load_in_L|nguồn]]; chấm ứng viên theo ràng buộc vật lý, an toàn [[2026-11-28_radar_Constraint-Aware_Test-Time_Sco|nguồn]]; tự nhất quán thống kê [[2026-11-21_radar_Partition_Prompt_Aggregate_Sta|nguồn]]; đối xứng hoá lúc test [[2026-11-21_radar_Test-Time_Symmetrization_Scali|nguồn]]; hình học không cần ảnh [[2026-11-28_radar_The_Missing_Root_Geometric_Ima|nguồn]].
- Thu nhỏ từ vựng đầu ra làm chuỗi suy luận hỏng trong khi trả lời trực tiếp vẫn ổn [[2026-12-03_radar_Chain-of-Thought_Breaks_at_Sma|nguồn]].
- Ghi thừa chữ số: 32,4–43,9% câu trả lời của 3 mô hình báo nhiều chữ số hơn độ chính xác của số đo cho phép, dù 1.619/1.620 đáp số đúng [[2026-12-03_radar_Too_Many_Digits_A_Test_of_Fals|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái (chi tiết)|Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái — chi tiết]]

## Nguồn (15)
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
