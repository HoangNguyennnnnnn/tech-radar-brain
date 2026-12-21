---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Partial Backpropagation
- Adam vs SGD
- VoxNexus-MT
- Projected Compression
- Quantization
updated: '2026-12-21'
status: draft
source_count: 4
---

# Tối ưu hóa và Nén kiến trúc Mô hình Học sâu

> 🔬 Nghiên cứu · 4 nguồn · 🗓 🆕 Mới 2026-12-09

## Điểm chính

- Lan truyền ngược một phần (LGPB-MC) giúp giảm 10,24% thời gian huấn luyện ResNet-18 trên CIFAR-10 với độ chính xác chỉ giảm 0,548%.
- Thử nghiệm trên 1.000 mô hình Transformer khẳng định khoảng cách giữa Adam và SGD thu hẹp đáng kể khi kích thước batch size giảm nhỏ.
- Projected Compression (PC) duy trì truy cập vào trọng số tiền huấn luyện nguyên bản thông qua mô-đun chiếu khả vi, vượt trội ở tỉ lệ nén cao (70–90%).
- VoxNexus-MT-0.6B sử dụng định dạng lượng hóa 1-bit mixed-precision (SPT1) với trọng số MLP 1,016-bit nhưng vẫn giữ được chất lượng dịch thuật tương đương bản gốc.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa và Nén kiến trúc Mô hình Học sâu (chi tiết)|Tối ưu hóa và Nén kiến trúc Mô hình Học sâu — chi tiết]]

## Nguồn (4)
- [[2026-12-09_radar_Partial_backpropagation_for_ef|Partial backpropagation for efficient neural network training and adaptation]] · [link](https://arxiv.org/abs/2612.11777) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Is_your_batch_size_the_problem|Is your batch size the problem? Revisiting the Adam-SGD gap in language modeling]] · [link](https://arxiv.org/abs/2506.12543) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_VoxNexus-MT-06B_Compact_Multil|VoxNexus-MT-0.6B: Compact Multilingual Translation from Structural Compression to Ultra-Low Bits]] · [link](https://arxiv.org/abs/2612.13263) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Projected_Compression_Trainabl|Projected Compression: Trainable Projection for Efficient Transformer Compression]] · [link](https://arxiv.org/abs/2506.22255) · 📅 Wed, 09 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Kỹ thuật Định lượng và Nén Trọng số Mô hình AI]]
- [[Radar — Kỹ thuật Nén Mô hình và Tối ưu hóa Huấn luyện LLM]]