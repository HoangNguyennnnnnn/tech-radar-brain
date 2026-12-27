---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-27
status: draft
source_count: 1
---

# Phương pháp lượng hóa 2-bit GLUQuant cho mô hình Diffusion MoE — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp lượng hóa 2-bit GLUQuant cho mô hình Diffusion MoE]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Nghiên cứu giải quyết vấn đề nén bộ nhớ cho các mô hình Diffusion MoE lớn. Tác giả phát hiện ra rằng hai ma trận của một GLU expert đọc không gian kích hoạt hoàn toàn khác nhau: `gate_up` đọc không gian chia sẻ toàn lớp (shared), trong khi `down_proj` đọc không gian riêng biệt từng expert (private). Do đó, hướng riêng biệt cần lượng thông tin gấp 3 lần hướng chia sẻ. GLUQuant tối ưu hóa việc phân bổ lượng hóa 2-bit dựa trên đặc tính hình học này, giúp nén mô hình hiệu quả mà không làm mất hiệu năng.

---

## Nguồn (1)
- [[2026-12-27_radar_GLUQuant_Leveraging_Expert_Act|GLUQuant: Leveraging Expert Activation Geometry for 2-Bit Diffusion MoEs]] · [link](https://arxiv.org/abs/2612.40315) · 📅 Sat, 26 Dec 2026 00:00:00 -0500
