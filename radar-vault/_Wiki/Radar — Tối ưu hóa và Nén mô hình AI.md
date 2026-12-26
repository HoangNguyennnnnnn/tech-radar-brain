---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- DuetQ
- SKIM
- LoopPrune
- AnomalyPruning
- MedScissor
- TTP
updated: '2026-12-26'
status: draft
source_count: 11
---

# Tối ưu hóa và Nén mô hình AI

> 📄 Thông tin · 11 nguồn · 🗓 🆕 Mới 2026-12-26

## Điểm chính

- Các kỹ thuật nén mô hình (quantization, pruning, distillation) đang tập trung vào việc duy trì độ chính xác trong khi giảm đáng kể chi phí tính toán.
- DuetQ tối ưu hóa đồng thời codebook và gán nhãn cho PTQ (Post-Training Quantization), đạt hiệu quả cao trên LLM và diffusion transformers.
- Các phương pháp nén chuyên biệt như SKIM (cho kỹ năng thủ tục), AnomalyPruning (cho phát hiện bất thường công nghiệp) và MedScissor (cho ảnh y tế) giúp giảm token đầu vào mà không làm mất thông tin quan trọng.
- TTP (Tactile Token Pruning) cho phép cắt giảm tới 88% token đầu vào trong xử lý xúc giác robot, tăng tốc độ suy luận đáng kể.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa và Nén mô hình AI (chi tiết)|Tối ưu hóa và Nén mô hình AI — chi tiết]]

## Nguồn (11)
- [[2026-12-26_radar_DuetQ_Jointly_Optimizing_Codeb|DuetQ: Jointly Optimizing Codebooks and Assignments for Low-Bit Post-Training Quantization]] · [link](https://arxiv.org/abs/2612.41241) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_Adaptive_Multi-Resolution_Proc|Adaptive Multi-Resolution Procedural Knowledge Compression for Large Language Models]] · [link](https://arxiv.org/abs/2606.12203) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_Look_It_Up_A_Static_Token_Tabl|Look It Up: A Static Token Table Carries Most of a Routed FFN's Gain]] · [link](https://arxiv.org/abs/2612.39962) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_Domain_Robust_Fast_And_Compact|Domain Robust, Fast, And Compact Neural Language Models]] · [link](https://arxiv.org/abs/2612.39947) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-25_radar_d3LLM_Ultra-Fast_Diffusion_LLM|d3LLM: Ultra-Fast Diffusion LLM using Pseudo-Trajectory Distillation]] · [link](https://arxiv.org/abs/2601.07568) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_LoopPrune_Evolutionary_Module_|LoopPrune: Evolutionary Module Selection with Iterative Execution for Efficient Large Language Model Compression]] · [link](https://arxiv.org/abs/2612.32834) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Lock_Settled_Tokens_Accelerati|Lock Settled Tokens: Accelerating Continuous Diffusion Language Models by Decoupling State Evolution from Recomputation]] · [link](https://arxiv.org/abs/2612.32271) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_AnomalyPruning_Crop-Adaptive_a|AnomalyPruning: Crop-Adaptive and Attention-Distilled Token Pruning for Industrial Anomaly Detection with Large Multimodal Models]] · [link](https://arxiv.org/abs/2612.40326) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_MedScissor_Towards_General_and|MedScissor: Towards General and Efficient Medical Image Understanding with Vision-Language Models]] · [link](https://arxiv.org/abs/2612.40296) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_Fast_Touch_Processing_via_Tact|Fast Touch Processing via Tactile Token Pruning]] · [link](https://arxiv.org/abs/2612.40345) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_A_Survey_on_Knowledge_Distilla|A Survey on Knowledge Distillation of Vision-Language Models]] · [link](https://arxiv.org/abs/2612.40399) · 📅 Fri, 25 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Kỹ thuật Định lượng và Nén Trọng số Mô hình AI]]