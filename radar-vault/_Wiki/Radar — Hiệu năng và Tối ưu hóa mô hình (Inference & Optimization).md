---
aliases:
- Marlin-4B
- Kanon
- HOLON
- FastLoop
- YuLan-Hybrid
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-12-30'
---

# Hiệu năng và Tối ưu hóa mô hình (Inference & Optimization)

> 📄 Thông tin · 10 nguồn · 🗓 🆕 Mới 2026-12-30

## Điểm chính

- Các mô hình "looped" (tái sử dụng lớp) đang cho thấy hiệu quả vượt trội về bộ nhớ và tốc độ so với mô hình truyền thống.
- Tối ưu hóa kernel (Kanon) và bộ tối ưu hóa (HOLON) giúp tăng tốc độ huấn luyện và suy luận đáng kể trên phần cứng chuyên dụng (NPU/GPU).
- Kỹ thuật "token routing" và "parallel decoding" giúp giảm độ trễ cho các [[Radar — Mô hình đa phương thức GPT-6.3 Astra từ OpenAI|mô hình đa phương thức]] và diffusion.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hiệu năng và Tối ưu hóa mô hình (Inference & Optimization) (chi tiết)|Hiệu năng và Tối ưu hóa mô hình (Inference & Optimization) — chi tiết]]

## Nguồn (10)
- [[2026-12-30_radar_ReDAPT_Recurrent_Depth_Adaptat|ReDAPT: Recurrent Depth Adaptation for Large Reasoning Models]] · [link](https://arxiv.org/abs/2612.44397) · 📅 2026-12-29T00:00:00.000Z
- [[2026-12-30_radar_Marlin-4B_26_GB_model_outperfo|Marlin-4B 2.6 GB model outperforms Mistral 24B and Gemma 12B at 115 T/s]] · [link](https://digestai.news/story/marlin-4b-2-6-gb-model-outperforms-mistral-24b-and-gemma-12b-at-115-t?utm_source=rss) · 📅 Thu, 24 Dec 2026 00:00:00 GMT
- [[2026-12-30_radar_YuLan-Hybrid_A_MoE_Language_Mo|YuLan-Hybrid: A MoE Language Model with Hybrid Linear and Sparse Attention]] · [link](https://arxiv.org/abs/2612.43935) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
- [[2026-12-30_radar_You_Cannot_Distill_What_You_Ca|You Cannot Distill What You Cannot See: Fast Pre-LLM Visual Token Routing for Multimodal LLMs]] · [link](https://arxiv.org/abs/2612.43259) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
- [[2026-12-30_radar_Kanon_Infrastructure-Level_Rec|Kanon: Infrastructure-Level Recursive Self-Improvement for LLM Accelerator Kernels]] · [link](https://arxiv.org/abs/2612.41831) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
- [[2026-12-30_radar_HOLON_Holographic_Fast-Weight_|HOLON: Holographic Fast-Weight Relativistic Optimization for Transformer and Post-Transformer Language Models]] · [link](https://arxiv.org/abs/2612.42618) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
- [[2026-12-30_radar_FastLoop_Accelerating_Inferenc|FastLoop: Accelerating Inference of Looped Language Models]] · [link](https://arxiv.org/abs/2612.43564) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
- [[2026-12-30_radar_Beyond_Global_Thresholds_Token|Beyond Global Thresholds: Token-Level Calibrated Adaptive Parallel Decoding for Diffusion Language Models]] · [link](https://arxiv.org/abs/2612.41959) · 📅 Tue, 29 Dec 2026 00:00:00 -0500
- [[2026-12-30_radar_C2A-Kernel-Bench_Benchmarking_|C2A-Kernel-Bench: Benchmarking Continuous Kernel Evolution for CUDA-to-Ascend Migration]] · [link](https://arxiv.org/abs/2612.44332) · 📅 2026-12-29T00:00:00.000Z
- [[2026-12-30_radar_Beyond_Left-to-Right_An_Empiri|Beyond Left-to-Right: An Empirical Study of Diffusion Large Language Models for Code Comprehension]] · [link](https://arxiv.org/abs/2612.42245) · 📅 Tue, 29 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token (chi tiết)]]