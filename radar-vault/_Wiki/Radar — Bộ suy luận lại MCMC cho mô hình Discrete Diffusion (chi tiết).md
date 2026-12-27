---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-27
status: draft
source_count: 1
---

# Bộ suy luận lại MCMC cho mô hình Discrete Diffusion — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ suy luận lại MCMC cho mô hình Discrete Diffusion]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Nghiên cứu đi sâu vào cơ chế lý thuyết của Discrete Diffusion. Khi sinh nhiều token song song, việc cập nhật các token có liên kết với nhau dựa trên bối cảnh cũ (stale context) làm giảm chất lượng văn bản. BReSC giải quyết triệt để vấn đề này bằng chính sách tái che (remasking) cân bằng entropy thỏa mãn điều kiện cân bằng chi tiết từng tọa độ, kết hợp quy trình tối ưu hóa online để nén nhiễu song song.

---

## Nguồn (1)
- [[2026-12-27_radar_MCMC-Guided_Remasking_for_Disc|MCMC-Guided Remasking for Discrete Diffusion: Bias-Controlled Parallel Inference]] · [link](https://arxiv.org/abs/2612.39913) · 📅 Sat, 26 Dec 2026 00:00:00 -0500
