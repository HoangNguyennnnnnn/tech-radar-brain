---
type: note
aliases:
- SPIFFY-MCMC
- MCMC
- Multi-Fidelity
- Fast-Slow Variables
- Gaussian Process
- Cosmological Inference
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
updated: '2026-12-27'
---

# Phương pháp lấy mẫu SPIFFY-MCMC cho mô hình xác suất phức tạp

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- SPIFFY-MCMC kết hợp lợi ích của cả hai phương pháp: lấy mẫu MCMC đa độ chính xác (multi-fidelity) và phân tách biến nhanh-chậm (fast-slow partitioning).
- Tận dụng các bản xấp xỉ giá rẻ để duyệt không gian mẫu nhanh, đồng thời khai thác chi phí biên thấp của các tham số nhiễu không có mô hình tiến (forward-model-free).
- Đạt hiệu suất lấy mẫu vượt trội hơn các phương pháp đơn lẻ trong giải bài toán hồi quy quy trình Gaussian, vũ trụ học và địa chấn học.
- Cung cấp đảm bảo lý thuyết chính quy về tốc độ [[Radar — Phương pháp học tăng cường — an toàn khi triển khai, bất định, lý thuyết hội tụ|hội tụ]] và lịch trình lấy mẫu lại tối ưu theo luật lũy thừa (power-law schedule).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp lấy mẫu SPIFFY-MCMC cho mô hình xác suất phức tạp (chi tiết)|Phương pháp lấy mẫu SPIFFY-MCMC cho mô hình xác suất phức tạp — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_SPIFFY-MCMC_Speed-Partitioned_|SPIFFY-MCMC: Speed-Partitioned InFerence with Fidelity laYers for MCMC]] · [link](https://arxiv.org/abs/2612.17898) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Bộ suy luận lại MCMC cho mô hình Discrete Diffusion]]