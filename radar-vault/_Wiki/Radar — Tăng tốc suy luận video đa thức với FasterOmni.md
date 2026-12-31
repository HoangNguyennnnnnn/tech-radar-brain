---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- FasterOmni
- Qwen2.5-Omni-7B
- Omnimodal LLM
- Codec-Aware
- Video Reasoning
updated: '2026-12-31'
status: draft
source_count: 1
---

# Tăng tốc suy luận video đa thức với FasterOmni

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-31

## Điểm chính

- FasterOmni giải quyết vấn đề quá tải bộ nhớ và độ trễ xử lý clip video dài 30-180 giây trên GPU đơn lẻ (24-32GB VRAM).
- Loại bỏ các điểm nghẽn mã hóa/giải mã bằng cách thao tác trực tiếp trên miền nén GOP.
- Đạt tốc độ suy luận end-to-end gấp 3,32 lần so với mô hình Qwen 32-frame gốc.
- Đạt tốc độ gấp 5,64 lần ở các câu hỏi nối tiếp (1.01 giây/truy vấn).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tăng tốc suy luận video đa thức với FasterOmni (chi tiết)|Tăng tốc suy luận video đa thức với FasterOmni — chi tiết]]

## Nguồn (1)
- [[2026-12-31_radar_FasterOmni_Training-Free_Codec|FasterOmni: Training-Free Codec-Aware and Pipeline-Accelerated Inference for Omnimodal Video Reasoning]] · [link](https://arxiv.org/abs/2612.46762) · 📅 Wed, 30 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Kỹ thuật FoRSE giảm ảo giác thời gian ở Video-LLM]]
- [[Radar — Hạn chế của Video-LLM trong tóm tắt bài giảng]]