---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-03
status: draft
source_count: 10
---

# Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa]] · 10 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Tin và nghiên cứu về cách đánh giá mô hình và agent cho đáng tin.

- Mô phỏng người dùng tin cậy cho workflow nhiều bước: bộ mô phỏng LLM hay trôi khỏi mục tiêu hoặc không thử hết lựa chọn, khiến lỗi bị quy sai cho trợ lý được đánh giá. [[2026-11-28_radar_Reliable_User_Simulation_in_Co|nguồn]]
- E2SIM: mô phỏng dài hạn hành vi đời thường của người dùng với trạng thái tiến hoá (mục tiêu, sở thích, hoạt động thay đổi theo thời gian). [[2026-11-27_radar_E2SIM_Long-Horizon_Simulation_|nguồn]]
- COGENT: kiến trúc nhận thức mô-đun cho mô phỏng người dùng bằng agent — tái hiện cách người cảm nhận, suy luận, hành động thay vì chỉ hoàn thành tác vụ. [[2026-11-27_radar_COGENT_A_Modular_Cognitive_Arc|nguồn]]
- Đánh giá agent khi không có đáp án chuẩn: góc nhìn tỉ lệ null, cho agent code/khoa học được giao làm end-to-end. [[2026-11-27_radar_Agent_Evaluation_Without_Groun|nguồn]]
- 'Giám khảo thừa hưởng prompt của bạn': thiên lệch nhãn trong các ví dụ mẫu của LLM-as-judge có hướng, không đối xứng. [[2026-11-24_radar_Your_Judge_Inherits_Your_Promp|nguồn]]
- Đánh giá LLM bền với giám khảo 'xấu có giới hạn': ước lượng hợp lý cực đại có ràng buộc để hoà nhãn người đắt nhưng tin cậy với nhãn LLM-judge rẻ nhưng nhiễu. [[2026-11-21_radar_Robust_LLM_Evaluation_with_Bou|nguồn]]
- Đánh giá tóm tắt nội dung phân cấp theo khung tốc độ–méo (rate–distortion) cho nội dung do mô hình sinh. [[2026-11-21_radar_Rate-distortion_Assessment_for|nguồn]]
- Phương pháp Bayes nhanh để định lượng bất định khi đánh giá AI thưa: prior Beta yếu chọn từ số liệu đánh giá công khai, cập nhật chính xác từ tối đa 31 kết quả. [[2026-11-21_radar_Fast_Bayesian_Methods_for_Unce|nguồn]]
- NVIDIA giới thiệu AutoFA — hướng tới cải thiện mô hình AI có mục tiêu. [[2026-12-01_radar_AutoFA_Towards_Targeted_AI_Imp|nguồn]]
- Hugging Face: hướng dẫn xây và duy trì một bộ đánh giá agentic — giao tác vụ, kiểm tra câu trả lời/hành động, cho điểm. [[2026-11-24_radar_How_to_build_and_maintain_an_a|nguồn]]

## Nguồn (10)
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
