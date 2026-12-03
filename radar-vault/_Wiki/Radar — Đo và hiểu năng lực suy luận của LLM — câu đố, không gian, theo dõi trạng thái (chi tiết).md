---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-03
status: draft
source_count: 13
---

# Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái]] · 13 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

13 bài arXiv đo và cải thiện năng lực suy luận của mô hình ngôn ngữ.

- Suy luận tương tự chuỗi chữ cái trên bảng chữ cái xáo trộn: so sánh 5 mô hình tiên phong qua 6 kiểu biến đổi. [[2026-12-01_radar_Alphabet-Sequence_Analogical_R|nguồn]]
- 'Tưởng tượng hình học không cần ảnh': phương pháp mới cho LLM hiểu không gian liên tục thay vì phải đoán hình học bằng lời. [[2026-11-28_radar_The_Missing_Root_Geometric_Ima|nguồn]]
- Puzzling-Bench: 23.777 câu đố do người viết (Puzzling Stack Exchange 2014–2026) có đáp án được cộng đồng xác minh, một phần ba kèm hình ảnh. [[2026-11-28_radar_Puzzling-Bench_Evaluating_Lang|nguồn]]
- Chấm điểm có ràng buộc lúc chạy để chọn ứng viên của LLM/VLM — câu trả lời có thể trôi chảy nhưng không an toàn, hợp lý về toán nhưng bất khả thi về vật lý. [[2026-11-28_radar_Constraint-Aware_Test-Time_Sco|nguồn]]
- LimoBench: LLM 'khôn đường phố' tới đâu — năng lực địa không gian cho hỏi đáp bản đồ và dịch vụ vị trí. [[2026-11-27_radar_LimoBench_How_Street_Smart_Are|nguồn]]
- 'Tải nhận thức ngoại lai' trong LLM: giống con người, riêng cách trình bày thông tin đã đủ làm đổi hiệu năng giải bài. [[2026-11-27_radar_Extraneous_Cognitive_Load_in_L|nguồn]]
- Chứng nhận độ sâu chứng minh 'không đường tắt' cho dữ liệu suy luận logic sinh tự động — chứng minh được cài sẵn chỉ cho cận trên của độ khó. [[2026-11-27_radar_Certify_What_You_Plant_Shortcu|nguồn]]
- Khi nào thật sự cần cấu trúc chương trình? Hiệu chỉnh độ khó của bài quy nạp chương trình bằng chứng chỉ, tránh ví dụ mà một quy tắc đơn cũng giải thích được. [[2026-11-21_radar_When_Is_Program_Structure_Requ|nguồn]]
- Đối xứng hoá lúc test: luật scaling cho học không phụ thuộc mô hình khi bài toán có cấu trúc đối xứng. [[2026-11-21_radar_Test-Time_Symmetrization_Scali|nguồn]]
- Đường tắt hay ghi nhớ? Xét lại việc làm hỏng dữ liệu (bỏ danh từ, xáo trộn từ) trong các tác vụ hiểu ngôn ngữ với LLM. [[2026-11-21_radar_Shortcuts_or_Memorisation_Revi|nguồn]]
- 'Partition, Prompt, Aggregate': tự nhất quán thống kê khi dùng LLM làm suy luận có điều kiện qua in-context learning. [[2026-11-21_radar_Partition_Prompt_Aggregate_Sta|nguồn]]
- Học 'đọc' sự kiện để theo dõi trạng thái chính xác với LLM đóng băng: bộ chọn đọc từng chuyển tiếp, thanh ghi số nguyên bên ngoài ghép kết quả. [[2026-11-21_radar_Learning_to_Read_Events_for_Ex|nguồn]]
- Thăm dò tối giản năng lực 'mô hình hoá nhiệm vụ' của LLM — làm việc mà bước kế tiếp phụ thuộc vào mọi thứ đã xảy ra, như agent chạy dài. [[2026-11-21_radar_A_minimal_probe_of_task_modeli|nguồn]]

## Nguồn (13)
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
