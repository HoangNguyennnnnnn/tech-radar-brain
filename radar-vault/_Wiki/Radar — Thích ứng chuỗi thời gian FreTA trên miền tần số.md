---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- FreTA
- Test-Time Adaptation
- Time Series Forecasting
- Global Spectral Shaping
- Spectral Cross-Variate Mixer
updated: '2026-12-29'
status: draft
source_count: 1
---

# Thích ứng chuỗi thời gian FreTA trên miền tần số

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- FreTA là khung thích ứng thời điểm kiểm thử (TTA) nhẹ giúp khắc phục sự suy giảm hiệu suất của mô hình dự báo chuỗi thời gian do dịch chuyển phân phối.
- Giải quyết 2 thách thức: Vướng mắc phổ (Spectral Entanglement - xu hướng và mùa vụ bị lẫn nhiễu) và Sai lệch không gian (Spatial Maladaptation - bỏ qua tương quan giữa các chuỗi).
- Áp dụng bộ hiệu chỉnh xu hướng Legendre và bộ định hình phổ Spectrum Shaper để điều chỉnh trên miền tần số toàn cục.
- Giảm trung bình 9.70% lỗi MSE trên 144 cấu hình thử nghiệm so với mô hình gốc và vượt trội hơn các phương pháp TTA hiện có.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Thích ứng chuỗi thời gian FreTA trên miền tần số (chi tiết)|Thích ứng chuỗi thời gian FreTA trên miền tần số — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Spectral_Test-Time_Adaptation_|Spectral Test-Time Adaptation for Multivariate Time Series Forecasting]] · [link](https://arxiv.org/abs/2612.18035) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Thuật toán Dự báo Xác suất và Phát hiện Bất thường Chuỗi Thời gian]]
- [[Radar — Cơ chế tương tác giữa các mục tiêu trong Test-Time Training (TTT)]]
- [[Radar — Khung R^2-Transfer dự báo chuỗi không gian - thời gian liên thành phố]]