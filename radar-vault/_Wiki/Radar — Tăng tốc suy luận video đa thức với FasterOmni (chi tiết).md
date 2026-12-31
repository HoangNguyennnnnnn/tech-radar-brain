---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-31
status: draft
source_count: 1
---

# Tăng tốc suy luận video đa thức với FasterOmni — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tăng tốc suy luận video đa thức với FasterOmni]] · 1 nguồn · 🗓 2026-12-31

## Tổng hợp đầy đủ

Mô hình đa thức như Qwen2.5-Omni-7B khi xử lý clip video dài tạo ra hơn 11,520 visual token, chiếm 30.05 GiB VRAM và tiêu tốn 59,9% thời gian vào việc giải mã frame. FasterOmni là hệ thống không cần huấn luyện lại, sử dụng cơ chế I-frame supply gate để kiểm tra số lượng keyframe trước khi giải mã. Kết hợp thuật toán trích xuất token KL-calibrated (VTW19) và bộ đệm prefetch bất đồng bộ, FasterOmni nâng tốc độ suy luận toàn trình lên 3,32 lần trên các bộ benchmark Video-MME, NExT-QA và MVBench.

---

## Nguồn (1)
- [[2026-12-31_radar_FasterOmni_Training-Free_Codec|FasterOmni: Training-Free Codec-Aware and Pipeline-Accelerated Inference for Omnimodal Video Reasoning]] · [link](https://arxiv.org/abs/2612.46762) · 📅 Wed, 30 Dec 2026 00:00:00 -0500
