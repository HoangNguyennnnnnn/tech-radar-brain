---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- TRAK Attribution
- Gradient-Based Data Curation
- ESM-2
- Protein Fitness Prediction
- LoRA
updated: '2026-12-29'
status: draft
source_count: 1
---

# Hạn chế của phương pháp gán quyền gán dữ liệu dựa trên độ dốc trong dự đoán

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-29

## Điểm chính

- Kiểm thử giả định sử dụng độ gán quyền dữ liệu dựa trên độ dốc (gradient-based data attribution - TRAK) để lọc dữ liệu huấn luyện dự đoán hiệu ứng biến thể protein.
- Tinh chỉnh mô hình ESM-2 đạt hệ số tương quan Spearman vĩ mô là 0,470 trên các protein độc lập.
- Việc lọc bỏ các protein bị gán quyền âm (negative attribution) bằng mô hình đại diện LoRA không giúp cải thiện hiệu năng so với việc dùng toàn bộ dữ liệu.
- Các công thức lọc dữ liệu theo mục tiêu thậm chí làm giảm hệ số Spearman từ -0,002 đến -0,015.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạn chế của phương pháp gán quyền gán dữ liệu dựa trên độ dốc trong dự đoán (chi tiết)|Hạn chế của phương pháp gán quyền gán dữ liệu dựa trên độ dốc trong dự đoán — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Attribution_Without_Action_Why|Attribution Without Action: Why Gradient-Based Data Curation Fails for Cross-Protein Fitness Prediction]] · [link](https://arxiv.org/abs/2612.30071) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phân tích hiệu quả phân bổ Rank trong tinh chỉnh LoRA]]