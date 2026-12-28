---
type: note
source_count: 17
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
updated: '2026-12-28'
---

# Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa]] · 17 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Tin và nghiên cứu về cách [[Radar — Nghiên cứu tối ưu hóa thuật toán, Đánh giá mô hình và Khoa học máy tính|đánh giá mô hình]] và agent cho đáng tin.

- [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|Mô phỏng người dùng]] tin cậy cho workflow nhiều bước: bộ mô phỏng LLM hay trôi khỏi mục tiêu hoặc không thử hết lựa chọn, khiến lỗi bị quy sai cho trợ lý được đánh giá. [[2026-11-28_radar_Reliable_User_Simulation_in_Co|nguồn]]
- E2SIM: mô phỏng dài hạn hành vi đời thường của người dùng với trạng thái tiến hoá (mục tiêu, sở thích, hoạt động thay đổi theo thời gian). [[2026-11-27_radar_E2SIM_Long-Horizon_Simulation_|nguồn]]
- COGENT: kiến trúc nhận thức mô-đun cho [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|mô phỏng người dùng]] bằng agent — tái hiện cách người cảm nhận, suy luận, hành động thay vì chỉ hoàn thành tác vụ. [[2026-11-27_radar_COGENT_A_Modular_Cognitive_Arc|nguồn]]
- Đánh giá agent khi không có đáp án chuẩn: góc nhìn tỉ lệ null, cho agent code/khoa học được giao làm end-to-end. [[2026-11-27_radar_Agent_Evaluation_Without_Groun|nguồn]]
- 'Giám khảo thừa hưởng prompt của bạn': thiên lệch nhãn trong các ví dụ mẫu của [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|LLM-as-judge]] có hướng, không đối xứng. [[2026-11-24_radar_Your_Judge_Inherits_Your_Promp|nguồn]]
- Đánh giá LLM bền với giám khảo 'xấu có giới hạn': ước lượng hợp lý cực đại có ràng buộc để hoà nhãn người đắt nhưng tin cậy với nhãn LLM-judge rẻ nhưng nhiễu. [[2026-11-21_radar_Robust_LLM_Evaluation_with_Bou|nguồn]]
- Đánh giá tóm tắt nội dung phân cấp theo khung tốc độ–méo (rate–distortion) cho nội dung do mô hình sinh. [[2026-11-21_radar_Rate-distortion_Assessment_for|nguồn]]
- Phương pháp Bayes nhanh để định lượng [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|bất định]] khi [[Radar — Khóa Học Đánh Giá Hệ Thống AI Do Google và Kaggle Tổ Chức|đánh giá AI]] thưa: prior Beta yếu chọn từ số liệu đánh giá công khai, cập nhật chính xác từ tối đa 31 kết quả. [[2026-11-21_radar_Fast_Bayesian_Methods_for_Unce|nguồn]]
- [[NVIDIA]] giới thiệu [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|AutoFA]] — hướng tới cải thiện mô hình AI có mục tiêu. [[2026-12-01_radar_AutoFA_Towards_Targeted_AI_Imp|nguồn]]
- [[Hugging Face]]: hướng dẫn xây và duy trì một bộ [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|đánh giá agentic]] — giao tác vụ, kiểm tra câu trả lời/hành động, cho điểm. [[2026-11-24_radar_How_to_build_and_maintain_an_a|nguồn]]

**🔄 Bổ sung 2026-12-04:**
7 bài arXiv (đăng 3/12) xem lại chính thước đo AI: giám khảo LLM, độ hợp lệ của benchmark và cách so sánh phương pháp.

- [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|CrossExam]] (5.713 bộ ảnh–câu trả lời chéo): 11 giám khảo mở và 4 giám khảo đóng chấm sai 37–84%; thường giám khảo có thấy bằng chứng trong ảnh nhưng thiên vị câu trả lời lấn át; đọc trạng thái nội bộ rồi gộp vào điểm cải thiện cả 6 giám khảo thử 5,5–29,1 điểm [[2026-12-03_radar_Seen_but_Overruled_Why_Multimo|nguồn]]
- Trên 19.269 câu hỏi tài chính kiểm chứng được bằng tính toán, 5 giám khảo LLM cho thấy thứ giám khảo được xem (có hay không có đáp án) làm thay đổi đại lượng nó thực sự đo [[2026-12-03_radar_What_the_Judge_Sees_Decides_Wh|nguồn]]
- Chấm toán olympic chỉ theo đáp số đo sai năng lực: mô hình có thể ra đúng đáp số mà không có lời giải hợp lệ; bài đề xuất lọc bỏ các bài đoán được đáp số [[2026-12-03_radar_Answer-Only_Accuracy_Measures_|nguồn]]
- Kiểm tra benchmark hỏi đáp video theo các phương châm hội thoại của Grice: phát hiện câu gán đáp án sai, câu có nhiều đáp án đúng, câu không có đáp án đúng [[2026-12-03_radar_Auditing_VideoQA_Benchmarks|nguồn]]
- AutoRankCS: xếp hạng hệ thống phân cụm văn bản bằng giám khảo LLM, không cần nhãn chuẩn (tách thành độ chính xác và độ phủ) [[2026-12-03_radar_AutoRankCS_Automatic_Ranking_o|nguồn]]
- Kiểm tra lại lo ngại 'thiên lệch nhìn trước' khi [[Radar — Khóa Học Đánh Giá Hệ Thống AI Do Google và Kaggle Tổ Chức|đánh giá AI]] trên thông tin trước mốc kiến thức, với các mô hình theo cách mở rộng quy mô hiện nay [[2026-12-03_radar_Scaling_Past_Memorization|nguồn]]
- Nghiên cứu có kiểm soát trên 5 benchmark phát hiện vật thể ảnh hồng ngoại nhiệt (hỗ trợ lái, giám sát ven đường): chênh lệch giữa phương pháp có vượt dao động giữa các lần huấn luyện không, và vật nào còn bị bỏ sót [[2026-12-03_radar_What_Limits_Thermal_Infrared_O|nguồn]]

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