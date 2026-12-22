---
aliases:
- Millrace
- Speculative Decoding
- Pipeline Training
- Feature Streaming
- Draft Model Training
- Qwen3
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-12-22'
---

# Hệ thống luồng dữ liệu Millrace huấn luyện mô hình dự đoán (Draft Model)

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- Millrace là hệ thống phát luồng dữ liệu (streaming system) giúp tăng tốc độ huấn luyện mô hình dự đoán (draft model) cho giải mã suy đoán (speculative decoding).
- Giải quyết chai nổ bộ nhớ và nghẽn I/O khi phải lưu trữ/chuẩn bị hàng triệu GB [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] (features) từ mô hình lớn (ví dụ 92B tham số).
- Dự đoán trước nhu cầu tái sử dụng [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] để giữ lại trong bộ nhớ nhanh ([[Radar — Hạ tầng dữ liệu và phần cứng AI|HBM]] Relay workers) hoặc tính toán lại khi cần.
- Giảm từ 40.5% đến 57.6% thời gian chuẩn bị [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] và huấn luyện mô hình draft trên [[Radar — Mô hình TriAD tích hợp Tự hồi quy và Khuếch tán trên một bộ khung AI|Qwen3-8B]] so với các hệ thống hiện đại nhất.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hệ thống luồng dữ liệu Millrace huấn luyện mô hình dự đoán (Draft Model) (chi tiết)|Hệ thống luồng dữ liệu Millrace huấn luyện mô hình dự đoán (Draft Model) — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Millrace_Efficient_Pipelined_T|Millrace: Efficient Pipelined Training for Speculative Decoding]] · [link](https://arxiv.org/abs/2612.17468) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Hệ thống MINT giám sát nội tại mô hình trong huấn luyện phân tán]]
- [[Radar — Học liên kết một vòng (One-Shot Federated Learning) với FedLatMix]]
- [[Radar — Tối ưu hóa kiến trúc và tăng tốc suy luận cho mô hình lớn (chi tiết)]]