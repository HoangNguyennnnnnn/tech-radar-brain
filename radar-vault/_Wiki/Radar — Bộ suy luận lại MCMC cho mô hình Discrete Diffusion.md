---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- BReSC
- Masked Diffusion Models
- MCMC
- Parallel Inference
- Staleness Bias
updated: '2026-12-27'
status: draft
source_count: 1
---

# Bộ suy luận lại MCMC cho mô hình Discrete Diffusion

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Mô hình khuếch tán ẩn (Masked Diffusion Models - MDMs) cho phép sinh token song song nhưng dễ bị lệch phân phối khi cập nhật token đồng thời.
- Đề xuất BReSC (Balanced Remasking with Staleness Control) - thuật toán lấy mẫu không cần huấn luyện lại dựa trên chuỗi Markov Monte Carlo (MCMC).
- Khắc phục 2 loại thiên kiến chính: Drift bias (do chuyển tiếp không cân bằng) và Staleness bias (do cập nhật token từ ngữ cảnh cũ).
- Đạt hiệu suất cao trên tập OpenWebText và các tác vụ hạ nguồn của LLaDA.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Bộ suy luận lại MCMC cho mô hình Discrete Diffusion (chi tiết)|Bộ suy luận lại MCMC cho mô hình Discrete Diffusion — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_MCMC-Guided_Remasking_for_Disc|MCMC-Guided Remasking for Discrete Diffusion: Bias-Controlled Parallel Inference]] · [link](https://arxiv.org/abs/2612.39913) · 📅 Sat, 26 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mất ổn định kết hợp thuộc tính trong Diffusion Transformer]]
- [[Radar — Phương pháp lấy mẫu SPIFFY-MCMC cho mô hình xác suất phức tạp]]
- [[Radar — Mô hình Sinh Flow Matching trong Khoa học Tự nhiên & Vũ trụ]]
- [[Radar — Phương pháp lấy mẫu SPIFFY-MCMC cho mô hình xác suất phức tạp (chi tiết)]]