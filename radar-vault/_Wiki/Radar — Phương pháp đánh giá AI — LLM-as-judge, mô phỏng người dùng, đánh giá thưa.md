---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["LLM-as-judge", "mô phỏng người dùng", "đánh giá agentic", "bất định", "AutoFA"]
updated: 2026-12-03
status: draft
source_count: 10
---

# Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa

> 🔬 Nghiên cứu · 10 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- Giám khảo LLM có thiên lệch: nhãn trong ví dụ mẫu lệch có hướng [[2026-11-24_radar_Your_Judge_Inherits_Your_Promp|nguồn]]; hoà nhãn người đắt với nhãn judge rẻ bằng ước lượng có ràng buộc [[2026-11-21_radar_Robust_LLM_Evaluation_with_Bou|nguồn]].
- Mô phỏng người dùng để đánh giá trợ lý: bộ mô phỏng hay trôi mục tiêu khiến lỗi bị quy sai [[2026-11-28_radar_Reliable_User_Simulation_in_Co|nguồn]]; mô phỏng hành vi dài hạn (E2SIM) [[2026-11-27_radar_E2SIM_Long-Horizon_Simulation_|nguồn]]; kiến trúc nhận thức (COGENT) [[2026-11-27_radar_COGENT_A_Modular_Cognitive_Arc|nguồn]].
- Đánh giá khi thiếu dữ liệu: không có đáp án chuẩn (tỉ lệ null) [[2026-11-27_radar_Agent_Evaluation_Without_Groun|nguồn]]; prior Beta từ số liệu công khai, cập nhật từ tối đa 31 kết quả [[2026-11-21_radar_Fast_Bayesian_Methods_for_Unce|nguồn]]; rate–distortion cho tóm tắt phân cấp [[2026-11-21_radar_Rate-distortion_Assessment_for|nguồn]].
- Thực hành: Hugging Face hướng dẫn xây và duy trì bộ đánh giá agentic [[2026-11-24_radar_How_to_build_and_maintain_an_a|nguồn]]; NVIDIA AutoFA hướng tới cải thiện mô hình có mục tiêu [[2026-12-01_radar_AutoFA_Towards_Targeted_AI_Imp|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa (chi tiết)|Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa — chi tiết]]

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
