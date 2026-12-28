---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- DeepSeek-V4.1
- WD-Mamba
- Unwrite
- TimeTD
- StratEdit
- ZOMoE
updated: '2026-12-28'
status: draft
source_count: 10
---

# 2. Tối ưu hóa & Hiệu suất mô hình AI

> 📄 Thông tin · 10 nguồn · 🗓 🆕 Mới 2026-12-04

## Điểm chính

- Chạy mô hình khổng lồ (748B tham số) trên phần cứng tiêu dùng (RTX 4090) nhờ tối ưu hóa bộ nhớ.
- Các kỹ thuật mới giúp giảm độ dài suy luận (Chain-of-Thought) mà không làm giảm độ chính xác.
- Phương pháp "Unwrite" cho phép xóa dữ liệu khỏi bộ nhớ mô hình mà không cần huấn luyện lại.
- Tối ưu hóa token (token pruning) và nén mô hình (quantization) để giảm chi phí vận hành.

## Nguồn (10)
- [[2026-12-04_radar_Unmodified_748B_DeepSeek-v41-F|Unmodified 748B DeepSeek-v4.1-Flash on one RTX 4090]] · [link](https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090) · 📅 Thu, 03 Dec 2026 20:30:54 +0000
- [[2026-12-04_radar_Where_Self-Hosted_Fine-Tuning_|Where Self-Hosted Fine-Tuning Overtakes Frontier In-Context Learning: A Measured Crossover on a Bounded Classification Task]] · [link](https://arxiv.org/abs/2612.03778) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Where_Compression_Hurts_Functi|Where Compression Hurts: Function-Space Sensitivity for Mixed-Precision Neural Network Quantization]] · [link](https://arxiv.org/abs/2612.03270) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_WD-Mamba_A_W-Mamba_Diffusion_M|WD-Mamba: A W-Mamba Diffusion Model for Enhancing Image Synthesis]] · [link](https://arxiv.org/abs/2612.03254) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Unwrite_Deleting_Records_from_|Unwrite: Deleting Records from Linear Attention Memory without Replay]] · [link](https://arxiv.org/abs/2612.04321) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Time_Tells_Difference_Temporal|Time Tells Difference: Temporal Mahalanobis-Guided Token Pruning in Large Video-Language Models]] · [link](https://arxiv.org/abs/2612.03269) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_StratEdit_Curing_Overthinking_|StratEdit: Curing Overthinking via 0.3% Weight Edits Without RL]] · [link](https://arxiv.org/abs/2612.04220) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Stepwise_Penalization_for_Leng|Stepwise Penalization for Length-Efficient Chain-of-Thought Reasoning]] · [link](https://arxiv.org/abs/2603.00296) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Stabilizing_Zeroth-Order_Fine-|Stabilizing Zeroth-Order Fine-Tuning of Mixture-of-Experts via One-Sided Estimation and Expert Replay]] · [link](https://arxiv.org/abs/2612.03361) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Search-Based_Context_Engineeri|Search-Based Context Engineering for AI Agents: Optimizing Token Usage and Task Performance]] · [link](https://arxiv.org/abs/2612.02484) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa và Kiến trúc mô hình AI]]
- [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU (chi tiết)]]
- [[Radar — Tối ưu hóa kiến trúc và tăng tốc suy luận cho mô hình lớn (chi tiết)]]
- [[Radar — Nghiên cứu Khoa học và Kỹ thuật AI mới (chi tiết)]]