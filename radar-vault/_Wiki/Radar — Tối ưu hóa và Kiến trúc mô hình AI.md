---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- DeepSpeed
- HomeoLayer
- DSALT
- DiffAR
- Native Sparse DeltaNet
- Muon Optimizer
updated: '2026-12-28'
status: draft
source_count: 7
---

# Tối ưu hóa và Kiến trúc mô hình AI

> 📄 Thông tin · 7 nguồn · 🗓 🆕 Mới 2026-12-28

## Điểm chính

- DeepSpeed cập nhật các kỹ thuật tối ưu hóa huấn luyện phân tán và hỗ trợ AMD GPU.
- HomeoLayer thay thế chuẩn hóa (normalization) bằng điều khiển ngưỡng (threshold) để giảm chi phí tính toán.
- DSALT và Native Sparse DeltaNet cải thiện hiệu suất xử lý ngữ cảnh dài thông qua cơ chế sparse attention và paging.
- DiffAR tách biệt quá trình mã hóa khối song song và giải mã tự hồi quy để tăng tốc độ suy luận.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa và Kiến trúc mô hình AI (chi tiết)|Tối ưu hóa và Kiến trúc mô hình AI — chi tiết]]

## Nguồn (7)
- [[2026-12-28_radar_deepspeedaiDeepSpeed|deepspeedai/DeepSpeed]] · [link](https://github.com/deepspeedai/DeepSpeed)
- [[2026-12-22_radar_Selecting_Weight_Decay_Paramet|Selecting Weight Decay Parameters in a Single Pass]] · [link](https://arxiv.org/abs/2612.29615) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_ASPIRE_A_Weight-Space_Programm|ASPIRE: A Weight-Space Programming System via Generalized Schur-Complement Absorption]] · [link](https://arxiv.org/abs/2612.29914) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Thresholds_Not_Normalization_A|Thresholds, Not Normalization: A Homeostatic Spiking Layer at Parity Without the Overhead]] · [link](https://arxiv.org/abs/2612.29758) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_DSALT_Sparse_Attention_with_Ad|DSALT: Sparse Attention with Adaptive Windows and Content-Selected Landmarks]] · [link](https://arxiv.org/abs/2612.17467) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_DiffAR_Intra-Block_Autoregress|DiffAR: Intra-Block Autoregressive Decoding for Efficient Diffusion Language Models]] · [link](https://arxiv.org/abs/2612.30417) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-22_radar_Native_Sparse_DeltaNet_Scaling|Native Sparse DeltaNet: Scaling Recurrent State via Hardware-Aligned Paging]] · [link](https://arxiv.org/abs/2612.30355) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa Mô hình AI, Quantization và Kernel GPU (chi tiết)]]
- [[Radar — Tối ưu hóa mô hình và so sánh hiệu năng lập trình AI (chi tiết)]]
- [[Radar — 2. Tối ưu hóa & Hiệu suất mô hình AI]]