---
type: note
aliases:
- LLM-as-judge
- mô phỏng người dùng
- đánh giá agentic
- bất định
- AutoFA
- CrossExam
- giám khảo đa phương thức
- độ hợp lệ benchmark
- VideoQA
- look-ahead bias
source_count: 17
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-28'
---

# Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa

> ⚠️ Vấn đề · 17 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Vấn đề

- Giám khảo LLM đa phương thức chấm sai 37–84% bộ thử CrossExam: có thấy bằng chứng trong ảnh nhưng thiên vị câu trả lời lấn át, trong khi các giám khảo này đang cấp điểm thưởng khi huấn luyện [[2026-12-03_radar_Seen_but_Overruled_Why_Multimo|nguồn]]. · 🗓 2026-12-04
- Benchmark có thể đo sai thứ cần đo: chấm toán olympic theo đáp số tính điểm cả lời giải sai [[2026-12-03_radar_Answer-Only_Accuracy_Measures_|nguồn]]; benchmark hỏi đáp video có câu gán đáp án sai, nhiều đáp án đúng hoặc không có đáp án đúng [[2026-12-03_radar_Auditing_VideoQA_Benchmarks|nguồn]]; thứ giám khảo được xem làm đổi đại lượng nó đo [[2026-12-03_radar_What_the_Judge_Sees_Decides_Wh|nguồn]]. · 🗓 2026-12-04

## Điểm chính

- Giám khảo LLM có thiên lệch: nhãn trong ví dụ mẫu lệch có hướng [[2026-11-24_radar_Your_Judge_Inherits_Your_Promp|nguồn]]; hoà nhãn người đắt với nhãn judge rẻ bằng ước lượng có ràng buộc [[2026-11-21_radar_Robust_LLM_Evaluation_with_Bou|nguồn]].
- Mô phỏng người dùng để đánh giá trợ lý: bộ mô phỏng hay trôi mục tiêu khiến lỗi bị quy sai [[2026-11-28_radar_Reliable_User_Simulation_in_Co|nguồn]]; mô phỏng hành vi dài hạn (E2SIM) [[2026-11-27_radar_E2SIM_Long-Horizon_Simulation_|nguồn]]; kiến trúc nhận thức (COGENT) [[2026-11-27_radar_COGENT_A_Modular_Cognitive_Arc|nguồn]].
- Đánh giá khi thiếu dữ liệu: không có đáp án chuẩn (tỉ lệ null) [[2026-11-27_radar_Agent_Evaluation_Without_Groun|nguồn]]; prior Beta từ số liệu công khai, cập nhật từ tối đa 31 kết quả [[2026-11-21_radar_Fast_Bayesian_Methods_for_Unce|nguồn]]; rate–distortion cho tóm tắt phân cấp [[2026-11-21_radar_Rate-distortion_Assessment_for|nguồn]].
- Thực hành: [[Hugging Face]] hướng dẫn xây và duy trì bộ đánh giá agentic [[2026-11-24_radar_How_to_build_and_maintain_an_a|nguồn]]; NVIDIA AutoFA hướng tới cải thiện mô hình có mục tiêu [[2026-12-01_radar_AutoFA_Towards_Targeted_AI_Imp|nguồn]].
- CrossExam (5.713 bộ): 11 giám khảo mở và 4 đóng chấm sai 37–84%; đọc trạng thái nội bộ của giám khảo rồi gộp vào điểm cải thiện cả 6 giám khảo thử 5,5–29,1 điểm [[2026-12-03_radar_Seen_but_Overruled_Why_Multimo|nguồn]].
- Đo lại độ hợp lệ của thước đo: lọc bài toán olympic đoán được đáp số [[2026-12-03_radar_Answer-Only_Accuracy_Measures_|nguồn]], kiểm tra benchmark VideoQA theo phương châm hội thoại của Grice [[2026-12-03_radar_Auditing_VideoQA_Benchmarks|nguồn]], 19.269 câu hỏi tài chính kiểm chứng được để xem giám khảo thật sự đo gì [[2026-12-03_radar_What_the_Judge_Sees_Decides_Wh|nguồn]].
- Giám khảo LLM thay nhãn chuẩn: xếp hạng hệ thống phân cụm văn bản không cần nhãn (AutoRankCS) [[2026-12-03_radar_AutoRankCS_Automatic_Ranking_o|nguồn]].
- Chênh lệch giữa phương pháp có thể nằm trong dao động giữa các lần huấn luyện: nghiên cứu có kiểm soát trên 5 benchmark phát hiện vật thể hồng ngoại nhiệt [[2026-12-03_radar_What_Limits_Thermal_Infrared_O|nguồn]]; thiên lệch nhìn trước khi đánh giá trên dữ liệu trước mốc kiến thức được kiểm tra lại với mô hình hiện đại [[2026-12-03_radar_Scaling_Past_Memorization|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa (chi tiết)|Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa — chi tiết]]

## Nguồn (17)
- [[2026-12-03_radar_Seen_but_Overruled_Why_Multimo|Seen but Overruled: Why Multimodal LLM Judges Miss Visual Errors and What Repairs Them]] · [link](https://arxiv.org/abs/2612.03224) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_What_the_Judge_Sees_Decides_Wh|What the Judge Sees Decides What It Measures: Checking Training Labels with LLM Judges on Verifiable Financial QA]] · [link](https://arxiv.org/abs/2612.04322) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Answer-Only_Accuracy_Measures_|Answer-Only Accuracy Measures the Wrong Construct: An Anti-Guessing Verification-Gap Protocol for Trustworthy Olympiad-Math Evaluation]] · [link](https://arxiv.org/abs/2612.02543) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Auditing_VideoQA_Benchmarks|Auditing VideoQA Benchmarks]] · [link](https://arxiv.org/abs/2612.02628) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_AutoRankCS_Automatic_Ranking_o|AutoRankCS: Automatic Ranking of Clustering Systems through LLM Judges]] · [link](https://arxiv.org/abs/2612.04124) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Scaling_Past_Memorization|Scaling Past Memorization]] · [link](https://arxiv.org/abs/2612.03106) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_What_Limits_Thermal_Infrared_O|What Limits Thermal Infrared Object Detection? A Controlled Study across Five Benchmarks]] · [link](https://arxiv.org/abs/2612.03070) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_Reliable_User_Simulation_in_Co|Reliable User Simulation in Complex Multi-Step Workflows]] · [link](https://arxiv.org/abs/2611.34044) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_E2SIM_Long-Horizon_Simulation_|E2SIM: Long-Horizon Simulation of Everyday Human Behavior with Evolving States]] · [link](https://arxiv.org/abs/2611.31641) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_COGENT_A_Modular_Cognitive_Arc|COGENT: A Modular Cognitive Architecture for Agentic User Simulation]] · [link](https://arxiv.org/abs/2611.31559) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Agent_Evaluation_Without_Groun|Agent Evaluation Without Ground Truth: A Null Proportion Perspective]] · [link](https://arxiv.org/abs/2611.31539) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Your_Judge_Inherits_Your_Promp|Your Judge Inherits Your Prompt: In-Context Label Bias in an LLM-as-Judge Is Directional, Not Symmetric]] · [link](https://arxiv.org/abs/2611.26881) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Robust_LLM_Evaluation_with_Bou|Robust LLM Evaluation with Boundedly Bad Judges: A Constrained Maximum Likelihood Approach]] · [link](https://arxiv.org/abs/2604.03257) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Rate-distortion_Assessment_for|Rate-distortion Assessment for Hierarchical Content Summarization]] · [link](https://arxiv.org/abs/2611.25151) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Fast_Bayesian_Methods_for_Unce|Fast Bayesian Methods for Uncertainty Quantification in Sparse AI Evaluation]] · [link](https://arxiv.org/abs/2611.24159) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-12-01_radar_AutoFA_Towards_Targeted_AI_Imp|AutoFA: Towards Targeted AI Improvement]] · [link](https://huggingface.co/blog/nvidia/autofa) · 📅 Mon, 30 Nov 2026 13:56:10 GMT
- [[2026-11-24_radar_How_to_build_and_maintain_an_a|How to build and maintain an agentic evaluation]] · [link](https://huggingface.co/blog/agentic-evals) · 📅 Mon, 23 Nov 2026 00:00:00 GMT

## Liên quan
- [[Radar — Đánh giá và Phương pháp luận AI]]
- [[Radar — Kỹ thuật Ensembling giảm tính không xác định của LLM Judge]]
- [[Radar — Độ lệch đánh giá của LLM trước câu hỏi chứa ngôn ngữ ẩn dụ]]
- [[Radar — Độ Tin cậy Hạn chế của LLM-as-a-Judge Trong Đánh giá Chiến lược Hội thoại]]
- [[Radar — Hạn chế và sai số tồn tại trong đánh giá và thực thi của LLM]]