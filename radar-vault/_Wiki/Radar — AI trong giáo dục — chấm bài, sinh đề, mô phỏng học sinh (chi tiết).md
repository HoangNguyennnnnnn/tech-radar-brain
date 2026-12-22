---
source_count: 14
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-18
---

# AI trong giáo dục — chấm bài, sinh đề, mô phỏng học sinh — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — AI trong giáo dục — chấm bài, sinh đề, mô phỏng học sinh]] · 14 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

8 bài arXiv về AI trong dạy học, chấm bài và tài liệu giảng dạy.

- Chấm bài viết tay bằng LLM đa phương thức: phương pháp và đánh giá thực nghiệm — AI khiến nhiều trường quay lại thi giấy, chấm số lượng lớn trở thành nút thắt. [[2026-12-01_radar_Automated_Grading_of_Handwritt|nguồn]]
- LLM [[Radar — AI trong giáo dục — chấm bài, sinh đề, mô phỏng học sinh|mô phỏng học sinh]] nhỏ tuổi bị 'rò năng lực' (thể hiện giỏi hơn vai được giao) — mất trung thực về kiến thức và quan niệm sai cần đóng vai. [[2026-11-28_radar_Too_Smart_for_Its_Own_Good_Cog|nguồn]]
- Linguistic Knowledge Benchmark: mô hình ngôn ngữ có nắm nền tảng ngôn ngữ cần cho dạy đọc lớp đầu ở các ngôn ngữ ít dữ liệu của nước thu nhập thấp và trung bình không. [[2026-11-28_radar_The_Linguistic_Knowledge_Bench|nguồn]]
- GaokaoMathGen: sinh bài toán cuối đề thi đại học [[Radar — AI trong giáo dục — chấm bài, sinh đề, mô phỏng học sinh|Gaokao]] (Trung Quốc) có điều khiển bằng cấu trúc [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|suy luận tiềm ẩn]], không chỉ đặc tả bề mặt. [[2026-11-27_radar_GaokaoMathGen_Chinese_Gaokao_M|nguồn]]
- Giải thích dựa trên [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]], ưu tiên độ trung thực, cho mô hình chấm bài viết tự động dùng [[Radar — Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM|transformer]]. [[2026-11-27_radar_Feature-Based_Explainability_o|nguồn]]
- Thiết kế hệ sinh thái học Python nhập môn tích hợp cho 16 bài lab: giải bài có giàn giáo, điều hướng kiểu tablet và trợ giúp AI. [[2026-11-27_radar_Designing_an_Integrated_Learni|nguồn]]
- VeriMath: sinh và kiểm chứng câu hỏi đánh giá toán theo chương trình học, có giáo viên trong vòng lặp (đúng toán, khớp chương trình, phù hợp lớp học). [[2026-11-21_radar_VeriMath_Human-in-the-Loop_Gen|nguồn]]
- Giáo trình thực hành nghiên cứu NLP có hệ thống: từ tách token, biểu diễn vector, học máy cổ điển tới [[Radar — Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM|transformer]], LLM, hệ đa phương thức và agentic. [[2026-11-21_radar_Natural_Language_Processing_An|nguồn]]

**🔄 Bổ sung 2026-12-04:**
3 bài arXiv (3/12) về [[Radar — AI trong giáo dục — chấm bài, sinh đề, mô phỏng học sinh|AI kèm học]], trợ giảng và [[Radar — AI trong giáo dục — chấm bài, sinh đề, mô phỏng học sinh|thi thích ứng]].

- [[Radar — AI trong giáo dục — chấm bài, sinh đề, mô phỏng học sinh|AI kèm học]] có cấu trúc có thể rút ngắn thời gian đạt chuẩn năng lực; ở Mỹ thời gian từ cử nhân tới tiến sĩ tăng từ 8,7 năm (1975) lên 10,9 năm (1995) rồi giảm còn 8,6 năm (2025) [[2026-12-03_radar_Beyond_the_Implant_AI_and_the_|nguồn]]
- Kết hợp CNN với lý thuyết đáp ứng câu hỏi ([[Radar — Kỹ thuật IRT biên hóa mục tiêu tối ưu hóa đánh giá xếp hạng LLM|IRT]]) trong [[Radar — AI trong giáo dục — chấm bài, sinh đề, mô phỏng học sinh|thi thích ứng]] trên máy để ước lượng năng lực chính xác hơn khi ít dữ liệu [[2026-12-03_radar_Convolutional_Neural_Network-D|nguồn]]
- So sánh [[Radar — AI trong giáo dục — chấm bài, sinh đề, mô phỏng học sinh|wiki do LLM biên soạn]] với RAG cho trợ giảng AI của môn học máy DS3001, khi tài liệu môn học thay đổi trong học kỳ [[2026-12-03_radar_LLM-Compiled_Wiki_versus_RAG_f|nguồn]]

**🔄 Bổ sung mới:**
Ứng dụng LLM trong giáo dục dịch chuyển từ giải bài tập sang phân tích sâu trạng thái tri thức người học:

- Khung Tóm tắt trạng thái tri thức (LIT): dùng sinh cấu trúc lặp lại tổng hợp lịch sử làm bài (lập trình/toán) thành nhận xét ngắn gọn; thử nghiệm trên 2.240 học sinh và triển khai thực tế cho 5.449 học sinh cùng 451 giáo viên, giữ được hầu hết tín hiệu dự đoán kết quả tương lai so với dữ liệu thô.
- Khung tạo micro-assessment: dùng Llama-3.1-70B-Instruct chia nhỏ câu hỏi kiểm tra phức tạp thành các câu hỏi con; tự động đánh giá theo 5 chiều (giữ nguyên ý định, độ bao phủ khái niệm, tính nguyên tử, độ dư thừa, trôi lệch ngữ nghĩa), đạt điểm chuyên gia 4.2/5.
- Nghiên cứu suy giảm năng lực toán (GradeDescent): các tác vụ tương tác với học sinh (truy vết tri thức, chấm điểm) đòi hỏi tập kỹ năng khác giải bài tập toán; mô hình toán yếu hơn cần gấp 2,5 lần dữ liệu fine-tuning để đuổi kịp mô hình mạnh, nhưng khoảng cách bị xóa bỏ hoàn toàn khi có đủ dữ liệu.

## Nguồn (14)
- [[2026-12-18_radar_Learner_Insight_Tracing_Natura|Learner Insight Tracing: Natural Language Knowledge States that Predict Future Work]] · [link](https://arxiv.org/abs/2612.27012) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_From_Macro_to_Micro_Intent-Awa|From Macro to Micro: Intent-Aware Micro-Assessment Generation]] · [link](https://arxiv.org/abs/2612.26970) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Does_Performance_on_Educationa|Does Performance on Educational Tasks Depend on LLMs' Math Ability?]] · [link](https://arxiv.org/abs/2612.25177) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Beyond_the_Implant_AI_and_the_|Beyond the Implant: AI and the Burden of Reaching the Scientific Frontier]] · [link](https://arxiv.org/abs/2612.02860) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Convolutional_Neural_Network-D|Convolutional Neural Network-Driven Item Response Theory: Mechanisms for Accuracy Improvement in Computerized Adaptive Testing]] · [link](https://arxiv.org/abs/2612.02461) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_LLM-Compiled_Wiki_versus_RAG_f|LLM-Compiled Wiki versus RAG for Classroom Question Answering]] · [link](https://arxiv.org/abs/2612.02851) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_Automated_Grading_of_Handwritt|Automated Grading of Handwritten Assessments with Multimodal Large Language Models: Methodology and Empirical Evaluation]] · [link](https://arxiv.org/abs/2611.35608) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_Too_Smart_for_Its_Own_Good_Cog|Too Smart for Its Own Good? Cognitive Fidelity and Competence Leakage in LLM Simulations of Young Learners]] · [link](https://arxiv.org/abs/2611.34042) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_The_Linguistic_Knowledge_Bench|The Linguistic Knowledge Benchmark: Do Language Models Know the Foundations of Early-Grade Literacy?]] · [link](https://arxiv.org/abs/2611.34823) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_GaokaoMathGen_Chinese_Gaokao_M|GaokaoMathGen: Chinese Gaokao Mathematics Finale Problem Generation Controlled by Latent Reasoning Structures]] · [link](https://arxiv.org/abs/2611.31823) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Feature-Based_Explainability_o|Feature-Based Explainability of Transformer Scoring Models: A Fidelity-First Framework for Automated Writing Assessment]] · [link](https://arxiv.org/abs/2611.33175) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Designing_an_Integrated_Learni|Designing an Integrated Learning Ecosystem for Introductory Python Programming: Scaffolded Problem Solving, Tablet-Inspired Navigation, and AI-Enhanced Instruction]] · [link](https://arxiv.org/abs/2611.33471) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_VeriMath_Human-in-the-Loop_Gen|VeriMath: Human-in-the-Loop Generation and Verification of Curriculum-Aligned Mathematics Assessment Items]] · [link](https://arxiv.org/abs/2611.23456) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Natural_Language_Processing_An|Natural Language Processing: An Applied Research Practicum From Classical Text Processing to Multimodal and Agentic Systems]] · [link](https://arxiv.org/abs/2605.03799) · 📅 Fri, 20 Nov 2026 00:00:00 -0500