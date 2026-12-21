---
source_count: 19
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-18
---

# Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái]] · 19 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

13 bài arXiv đo và cải thiện năng lực suy luận của mô hình ngôn ngữ.

- Suy luận tương tự chuỗi chữ cái trên bảng chữ cái xáo trộn: so sánh 5 mô hình tiên phong qua 6 kiểu biến đổi. [[2026-12-01_radar_Alphabet-Sequence_Analogical_R|nguồn]]
- 'Tưởng tượng hình học không cần ảnh': phương pháp mới cho LLM hiểu không gian liên tục thay vì phải đoán hình học bằng lời. [[2026-11-28_radar_The_Missing_Root_Geometric_Ima|nguồn]]
- [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|Puzzling-Bench]]: 23.777 câu đố do người viết (Puzzling Stack Exchange 2014–2026) có đáp án được cộng đồng xác minh, một phần ba kèm hình ảnh. [[2026-11-28_radar_Puzzling-Bench_Evaluating_Lang|nguồn]]
- Chấm điểm có ràng buộc lúc chạy để chọn ứng viên của LLM/VLM — câu trả lời có thể trôi chảy nhưng không an toàn, hợp lý về toán nhưng bất khả thi về vật lý. [[2026-11-28_radar_Constraint-Aware_Test-Time_Sco|nguồn]]
- LimoBench: LLM 'khôn đường phố' tới đâu — năng lực [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|địa không gian]] cho hỏi đáp bản đồ và dịch vụ vị trí. [[2026-11-27_radar_LimoBench_How_Street_Smart_Are|nguồn]]
- 'Tải nhận thức ngoại lai' trong LLM: giống con người, riêng cách trình bày thông tin đã đủ làm đổi hiệu năng giải bài. [[2026-11-27_radar_Extraneous_Cognitive_Load_in_L|nguồn]]
- Chứng nhận độ sâu chứng minh 'không đường tắt' cho dữ liệu suy luận logic sinh tự động — chứng minh được cài sẵn chỉ cho cận trên của độ khó. [[2026-11-27_radar_Certify_What_You_Plant_Shortcu|nguồn]]
- Khi nào thật sự cần cấu trúc chương trình? Hiệu chỉnh độ khó của bài quy nạp chương trình bằng chứng chỉ, tránh ví dụ mà một quy tắc đơn cũng giải thích được. [[2026-11-21_radar_When_Is_Program_Structure_Requ|nguồn]]
- Đối xứng hoá lúc test: luật scaling cho học không phụ thuộc mô hình khi bài toán có cấu trúc đối xứng. [[2026-11-21_radar_Test-Time_Symmetrization_Scali|nguồn]]
- Đường tắt hay ghi nhớ? Xét lại việc làm hỏng dữ liệu (bỏ danh từ, xáo trộn từ) trong các tác vụ hiểu ngôn ngữ với LLM. [[2026-11-21_radar_Shortcuts_or_Memorisation_Revi|nguồn]]
- 'Partition, Prompt, Aggregate': tự nhất quán thống kê khi dùng LLM làm suy luận có điều kiện qua in-context learning. [[2026-11-21_radar_Partition_Prompt_Aggregate_Sta|nguồn]]
- Học 'đọc' sự kiện để [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|theo dõi trạng thái]] chính xác với LLM đóng băng: bộ chọn đọc từng chuyển tiếp, thanh ghi số nguyên bên ngoài ghép kết quả. [[2026-11-21_radar_Learning_to_Read_Events_for_Ex|nguồn]]
- Thăm dò tối giản năng lực 'mô hình hoá nhiệm vụ' của LLM — làm việc mà bước kế tiếp phụ thuộc vào mọi thứ đã xảy ra, như agent chạy dài. [[2026-11-21_radar_A_minimal_probe_of_task_modeli|nguồn]]

**🔄 Bổ sung 2026-12-04:**
2 bài arXiv (3/12) về những chỗ hỏng khó thấy trong suy luận và tính toán của LLM.

- Thu nhỏ bộ [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|từ vựng đầu ra]] làm [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|chuỗi suy luận]] (CoT) hỏng trong khi trả lời trực tiếp vẫn ổn; phép thử cắt từ vựng hiện chỉ đo trả lời trực tiếp [[2026-12-03_radar_Chain-of-Thought_Breaks_at_Sma|nguồn]]
- Thử 180 phép tính với 3 mô hình (4.860 câu trả lời): 32,4–43,9% câu trả lời ghi thừa chữ số so với độ chính xác của số liệu đầu vào dù 1.619/1.620 đáp số đúng; nhắc quy tắc chữ số có nghĩa giảm lỗi ít nhất 32,2 điểm % [[2026-12-03_radar_Too_Many_Digits_A_Test_of_Fals|nguồn]]

**🔄 Bổ sung 2026-12-18:**
Hiểu rõ cách LLM xử lý thông tin và suy luận giúp tối ưu hóa hiệu năng và chi phí tính toán. Kỹ thuật [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|MPO]] giải quyết hiện tượng mô hình suy luận toán bị ám thị bởi các nháp bài giải sai trước đó, giúp giảm khoảng cách chênh lệch độ chính xác khi gặp bản nháp sai xuống còn 8,33 điểm trên MATH. Benchmark CE-Agree thử nghiệm cấu trúc câu lồng đôi (double center embedding) chứng minh các LLM từ 124M đến 72B đều giảm độ chính xác ở động từ giữa V2 khi danh từ NP1 bất đồng số với từ quản lý. Trong dự báo hành vi con người, việc phân rã Likelihood cho thấy bài huấn luyện hành vi chủ yếu dạy mô hình về định dạng câu trả lời và thiên kiến lặp lại lựa chọn được thưởng. Cuối cùng, SkipStop giải quyết lãng phí tính toán ở các mô hình suy luận lai (hybrid reasoning): bằng cách dùng một bản sao frozen làm giáo viên tự giám sát độ hội tụ của câu trả lời, SkipStop giúp mô hình giảm 40% số token suy nghĩ trên các bài toán dễ mà vẫn giữ nguyên độ chính xác.

---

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