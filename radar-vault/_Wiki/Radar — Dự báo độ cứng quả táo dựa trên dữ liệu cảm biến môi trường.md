---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["History-Conditioned", "Apple Firmness", "Smart Sensors", "Time Series", "OLS", "Ridge Regression", "LSTM", "GRU"]
updated: 2026-12-22
status: draft
source_count: 1
---

# Dự báo độ cứng quả táo dựa trên dữ liệu cảm biến môi trường

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- Xây dựng quy trình dự báo độ cứng quả táo kết hợp lịch sử cảm biến thông minh, khoảng thời gian dự báo và thông số nhiệt độ/độ ẩm tương lai.
- Sử dụng bộ dữ liệu 17 điều kiện đánh giá phòng thí nghiệm, mỗi điều kiện gồm 180 phép đo độ cứng (kg).
- So sánh các mô hình chuỗi thời gian sâu (LSTM, GRU) với 8 mô hình dữ liệu bảng (tabular models).
- Mô hình bình phương tối thiểu thông thường (OLS) đạt sai số MAE kiểm thử 0.1373 kg; Mô hình Ridge Regression đạt MAE thấp nhất 0.1166 kg.
- Các mô hình hồi quy cổ điển đơn giản (Ridge/OLS) đạt độ chính xác vượt trội hơn các mô hình mạng nơ-ron phức tạp như GRU (0.1430 kg) và LSTM (0.1636 kg).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Dự báo độ cứng quả táo dựa trên dữ liệu cảm biến môi trường (chi tiết)|Dự báo độ cứng quả táo dựa trên dữ liệu cảm biến môi trường — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_History-Conditioned_Apple_Firm|History-Conditioned Apple Firmness Prediction from Smart-Apple Sensor Records: A Comparison of Recurrent and Tabular Models]] · [link](https://arxiv.org/abs/2612.29743) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
