---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-29
status: draft
source_count: 1
---

# LIGER: Thuật toán chỉ số hóa bit thấp tăng tốc Sparse Attention — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — LIGER- Thuật toán chỉ số hóa bit thấp tăng tốc Sparse Attention]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Chú ý thưa (Sparse attention) giúp giảm chi phí tính toán bằng cách chọn lọc token, nhưng bản thân bộ chỉ số hóa (indexer) vẫn tốn nhiều chi phí khi phải tìm kiếm trên toàn bộ tiền tố ở ngữ cảnh siêu dài. Nghiên cứu (arXiv:2612.17562v1) giới thiệu LIGER – giải pháp thiết kế riêng cho hai giai đoạn suy luận khác nhau: giai đoạn nạp dữ liệu (prefill) và giải mã (decode).

Trong giai đoạn prefill, LIGER gom nhóm query và head để chấm điểm bit thấp, tạo tập ứng viên nhanh chóng trước khi tinh chỉnh bằng điểm native. Trong giai đoạn decode, thuật toán dùng các thùng điểm bit thấp để chọn lọc và giữ chấm điểm FP8. Nhờ tái sử dụng toán tử và hợp nhất kernel, LIGER đạt tốc độ chọn tiền tố nhanh gấp 6,74 lần trên mô hình DeepSeek-V3.2 ở chuỗi độ dài 128K token, duy trì độ thu hồi 98,34% và nâng tốc độ chung của mô hình lên 1,67 lần mà không làm sụt giảm chất lượng đầu ra.

---

## Nguồn (1)
- [[2026-12-15_radar_Accelerating_Learned_Sparse_At|Accelerating Learned Sparse Attention via Low-bit Indexing with Grouped Execution and Refinement]] · [link](https://arxiv.org/abs/2612.17562) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
