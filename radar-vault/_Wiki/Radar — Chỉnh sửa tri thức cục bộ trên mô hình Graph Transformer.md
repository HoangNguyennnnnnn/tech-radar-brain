---
type: note
aliases:
- Knowledge Editing
- Graph Transformers
- Causal Mediation Analysis
- Key-Value Remapping
- Catastrophic Forgetting
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-27'
---

# Chỉnh sửa tri thức cục bộ trên mô hình Graph Transformer

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- Xây dựng khung chỉnh sửa tri thức (knowledge editing) đầu tiên dành riêng cho mô hình Graph Transformer trên dữ liệu cấu trúc đồ thị.
- Sử dụng phân tích trung gian nhân quả (causal mediation analysis) để xác định chính xác các mô-đun và tầng lưu trữ tri thức thực tế.
- Áp dụng mục tiêu chỉnh sửa tái ánh xạ Key-Value cục bộ, tránh việc phải huấn luyện lại toàn bộ hoặc gây [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]] thảm họa ([[Radar — Vấn đề và Thách thức trong triển khai AI|catastrophic forgetting]]).
- Đánh giá thành công trên 8 tập dữ liệu thuộc 3 tác vụ: phân loại đồ thị, phân loại nút và dự đoán liên kết.
- Hỗ trợ cả 3 kịch bản: chỉnh sửa đơn đơn lẻ, chỉnh sửa theo lô và chỉnh sửa nối tiếp nhiều tri thức.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Chỉnh sửa tri thức cục bộ trên mô hình Graph Transformer (chi tiết)|Chỉnh sửa tri thức cục bộ trên mô hình Graph Transformer — chi tiết]]

## Nguồn (1)
- [[2026-12-10_radar_Locating_and_Editing_Factual_A|Locating and Editing Factual Associations in Graph Transformers]] · [link](https://arxiv.org/abs/2612.14774) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — CODE- Chỉnh sửa tri thức nhân quả thông qua tự chắt lọc On-Policy]]
- [[Radar — Khung GMM-RAG truy xuất đa phương thức kết hợp Đồ thị tri thức]]