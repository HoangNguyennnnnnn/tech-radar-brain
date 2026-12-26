---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-26
status: draft
source_count: 11
---

# Tối ưu hóa và Nén mô hình AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa và Nén mô hình AI]] · 11 nguồn · 🗓 2026-12-26

## Tổng hợp đầy đủ

Các nghiên cứu mới tập trung vào việc giải quyết bài toán đánh đổi giữa hiệu suất và tài nguyên. **DuetQ** cải thiện PTQ bằng cách tách biệt tổn thất tái tạo lớp và lượng tử hóa rời rạc, mang lại giải pháp chính xác cho các mô hình từ 1B đến 14B tham số. Trong lĩnh vực LLM, **SKIM** và **LoopPrune** đưa ra các hướng tiếp cận mới: SKIM sử dụng token mềm để nén các kỹ năng thủ tục, trong khi LoopPrune biến nén mô hình thành quá trình tái khám phá kiến trúc thông qua tiến hóa.

Đối với các ứng dụng chuyên biệt, **AnomalyPruning** và **MedScissor** giải quyết vấn đề dư thừa token trong các mô hình đa phương thức (VLM) khi xử lý ảnh độ phân giải cao hoặc ảnh y tế, giúp giảm KV cache và tăng tốc độ prefill. Đặc biệt, **TTP** chứng minh rằng việc cắt tỉa token không chỉ áp dụng cho văn bản/hình ảnh mà còn rất hiệu quả trong robot học (xúc giác), giúp các hệ thống nhúng như NVIDIA Jetson đạt tốc độ xử lý cao hơn. Cuối cùng, khảo sát về **Knowledge Distillation** cho VLM (bài 29) cung cấp cái nhìn hệ thống về các phương pháp nén mô hình đa phương thức hiện nay.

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
