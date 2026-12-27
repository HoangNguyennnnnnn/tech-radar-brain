---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- MarketChartBench
- Multimodal LLM
- Numerical Claim Extraction
- Financial OCR
- Period Errors
updated: '2026-12-27'
status: draft
source_count: 1
---

# MarketChartBench: Thử nghiệm trích xuất số liệu từ báo cáo thị trường

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Vấn đề

- Các mô hình AI đa phương thức hiện tại gặp khó khăn lớn trong việc trích xuất trọn vẹn bản ghi số liệu (gồm giá trị, đơn vị, mốc thời gian, loại khẳng định) từ báo cáo tài chính, chỉ đạt điểm F1 trung bình là 0.73. · 🗓 2026-12-27
- Lỗi mốc thời gian (Period errors) là nguyên nhân chính gây sai sót (chiếm 77% các bản ghi khớp bị thiếu hoặc sai thời gian), và việc bổ sung hướng dẫn chi tiết vẫn không giúp cải thiện ổn định chỉ số này. · 🗓 2026-12-27

## Điểm chính

- Đánh giá 8 mô hình đa phương thức trên MarketChartBench gồm 40 trang báo cáo thị trường/quỹ đầu tư với 523 bản ghi tham chiếu do con người duyệt.
- Trung bình các mô hình tìm được 98% giá trị số thuần túy, nhưng điểm F1 cho bản ghi hoàn chỉnh (complete-record F1) chỉ đạt 0.73 (dao động 0.67 - 0.78).
- Chi phí API cao hơn không đồng nghĩa với điểm số cao hơn; Cloud OCR tìm được nhiều giá trị hơn nhưng nhập vào mô hình lại cho ra ít bản ghi hoàn chỉnh hơn so với đọc trực tiếp ảnh trang.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — MarketChartBench- Thử nghiệm trích xuất số liệu từ báo cáo thị trường (chi tiết)|MarketChartBench: Thử nghiệm trích xuất số liệu từ báo cáo thị trường — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_MarketChartBench_Evaluating_Co|MarketChartBench: Evaluating Complete Numerical Claim Extraction from Market Reports]] · [link](https://arxiv.org/abs/2612.32316) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tính thiếu ổn định trong tư vấn tài chính cá nhân của LLM]]