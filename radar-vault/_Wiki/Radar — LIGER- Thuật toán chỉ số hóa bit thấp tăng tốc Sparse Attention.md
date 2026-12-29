---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["LIGER", "Sparse Attention", "Low-bit Indexing", "DeepSeek-V3.2", "Prefill Speedup"]
updated: 2026-12-29
status: draft
source_count: 1
---

# LIGER: Thuật toán chỉ số hóa bit thấp tăng tốc Sparse Attention

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-29

## Điểm chính

- LIGER là thuật toán chỉ số hóa (indexer) bit thấp dành cho Sparse Attention, giải quyết nghẽn truy cập ngữ cảnh dài trong giai đoạn Prefill và Decode.
- Prefill: sử dụng chấm điểm bit thấp gom nhóm Query/Head kết hợp tinh chỉnh per-query.
- Decode: dùng các thùng điểm bit thấp (low-bit score bins) kết hợp chấm điểm FP8 native.
- Tăng tốc độ chọn tiền tố (prefill-selector) lên 6,74 lần trên DeepSeek-V3.2 ở ngữ cảnh 128K với độ thu hồi (recall) đạt 98,34%.
- Tăng tốc độ toàn trình (end-to-end) lên tới 1,67 lần trên DeepSeek-V3.2 và GLM-5.2 mà độ chính xác giảm chưa tới 1%.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — LIGER- Thuật toán chỉ số hóa bit thấp tăng tốc Sparse Attention (chi tiết)|LIGER: Thuật toán chỉ số hóa bit thấp tăng tốc Sparse Attention — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Accelerating_Learned_Sparse_At|Accelerating Learned Sparse Attention via Low-bit Indexing with Grouped Execution and Refinement]] · [link](https://arxiv.org/abs/2612.17562) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
