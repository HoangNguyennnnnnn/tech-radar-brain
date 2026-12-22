---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- VQ-LLMTS
- Time Series Forecasting
- Vector Quantization
- RVQ
- Temporal Codebook
- M4 Benchmark
updated: '2026-12-22'
status: draft
source_count: 1
---

# Mô hình VQ-LLMTS xử lý và dự báo chuỗi thời gian bằng Lượng tử hóa Vectơ

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- VQ-LLMTS tích hợp dữ liệu chuỗi thời gian liên tục vào từ vựng rời rạc của LLM thông qua kỹ thuật lượng tử hóa vectơ thặng dư (RVQ).
- Xây dựng từ điển mã thời gian (temporal codebook) phân cấp từ dữ liệu tổng hợp lai, sau đó căn chỉnh token ngữ nghĩa và thời gian.
- Mô hình sinh tạo ra cả văn bản và token thời gian qua một đầu ra chung; biến thể hồi quy cung cấp dự báo số liệu trực tiếp.
- Đạt chỉ số OWA trọng số 0.8685 trên bộ dữ liệu M4 mà không cần văn bản tương lai và 0.8485 khi có ngữ cảnh PatchTST.
- Dẫn đầu trên 5 chỉ số thấu hiểu chuỗi thời gian tổng hợp và đạt RCRPS điều kiện ngữ cảnh thấp nhất.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình VQ-LLMTS xử lý và dự báo chuỗi thời gian bằng Lượng tử hóa Vectơ (chi tiết)|Mô hình VQ-LLMTS xử lý và dự báo chuỗi thời gian bằng Lượng tử hóa Vectơ — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_VQ-LLMTS_Vector_Quantization-b|VQ-LLMTS: Vector Quantization-based Large Language Models for Time Series Forecasting and Understanding]] · [link](https://arxiv.org/abs/2612.30433) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Học máy áp dụng cho Khoa học Tự nhiên và Kỹ thuật]]
- [[Radar — Chuỗi Thời gian & Phát hiện Bất thường]]
- [[Radar — Khung R^2-Transfer dự báo chuỗi không gian - thời gian liên thành phố]]