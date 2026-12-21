---
aliases:
- MinervaE
- Layer Pruning
- Weight-space programming
- D\'ej\`a Vu
- IMPACT
source_count: 15
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-19'
---

# Đánh giá và huấn luyện mô hình ngôn ngữ

> 🔬 Nghiên cứu · 15 nguồn · 🗓 🆕 Mới 2026-12-19

## Điểm chính

- **MinervaE**: Mô hình MoE 20B [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|đa ngôn ngữ]] sử dụng hai ngôn ngữ trục (Anh và Ý) để tối ưu hóa hiệu quả huấn luyện.
- **D\'ej\`a Vu**: Phương pháp đo lường tỷ lệ văn bản do AI tạo ra trong dữ liệu huấn luyện bằng cách sử dụng chính mô hình đó.
- **Layer Pruning**: Việc cắt tỉa lớp mô hình làm mất khả năng định dạng câu trả lời (letter format) hơn là mất kiến thức thực tế.
- **Weight-space programming (WSP)**: Khả năng đọc/ghi trọng số mạng thần kinh của LLM được cải thiện đáng kể khi kết hợp với công cụ bên ngoài và huấn luyện suy luận (reasoning).
- **Hiệu quả ngôn ngữ**: Việc chọn tokenizer và ngôn ngữ phù hợp (ví dụ: tiếng Trung) có thể giảm đáng kể chi phí huấn luyện so với các mô hình chỉ tập trung vào tiếng Anh.

## Nguồn (15)
- [[2026-12-19_radar_Representation_Regularization_|Representation Regularization and Human Alignment in Embedding-Based Text Evaluation]] · [link](https://arxiv.org/abs/2612.27932) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_MinervaE_Training_an_Open-Sour|MinervaE: Training an Open-Source Multilingual MoE with Two Pivot Languages]] · [link](https://arxiv.org/abs/2612.27322) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_What_Does_Layer_Pruning_Remove|What Does Layer Pruning Remove? Answer Format and Knowledge in Depth-Pruned Language Models]] · [link](https://arxiv.org/abs/2612.27951) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Using_LLM-Generated_Scale_Resp|Using LLM-Generated Scale Responses in Structural Equation Modeling: A Tutorial From Generation to Psychometric Checks]] · [link](https://arxiv.org/abs/2612.27941) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Tool_Use_and_Reasoning_are_Key|Tool Use and Reasoning are Key to Weight Space Programming with Open-Weight LLMs]] · [link](https://arxiv.org/abs/2612.27474) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Old-Unit_Tool_Histories_and_Fi|Old-Unit Tool Histories and First-Call Encoding Errors After a Contract Upgrade]] · [link](https://arxiv.org/abs/2612.28359) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Measuring_AI_Text_in_Training_|Measuring AI Text in Training Data Without a Detector: The D\'ej\`a Vu Method]] · [link](https://arxiv.org/abs/2612.28223) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Knowing_That_Knowing_How_Not_K|Knowing That, Knowing How, Not Knowing When: Conditional Knowledge Failures in LLM Reasoning]] · [link](https://arxiv.org/abs/2612.28209) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Where_Does_the_Alignment_Lie_W|Where Does the Alignment Lie? What Language Models and Reading Brains Actually Share]] · [link](https://arxiv.org/abs/2612.28320) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_The_Architecture_Was_Doing_the|The Architecture Was Doing the Work: Why NLI Debiasing Results Do Not Generalise]] · [link](https://arxiv.org/abs/2612.28077) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Reliable_Activation_Steering_u|Reliable Activation Steering under Sampling]] · [link](https://arxiv.org/abs/2612.27282) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Predictable_Output_Harmonics_W|Predictable Output Harmonics When Key Quantization Breaks RoPE Shift Invariance]] · [link](https://arxiv.org/abs/2612.27635) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_IMPACT_Importance-Aware_Prefix|IMPACT: Importance-Aware Prefix Alignment for Cross-Tokenizer Knowledge Distillation]] · [link](https://arxiv.org/abs/2612.28156) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_How_Language_Structure_Shapes_|How Language Structure Shapes Cross-Lingual Model Merging]] · [link](https://arxiv.org/abs/2612.27812) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_From_Linguistic_Information_De|From Linguistic Information Density to Pretraining Efficiency: Evidence from Chinese-English Parallel Texts]] · [link](https://arxiv.org/abs/2612.28351) · 📅 Fri, 18 Dec 2026 00:00:00 -0500

## Liên quan
- [[MinerU2.5-Pro (phân tích tài liệu hướng dữ liệu)]]
- [[Radar — Xử lý ngôn ngữ và dữ liệu văn bản — tác giả, văn bản cổ, tokenization]]