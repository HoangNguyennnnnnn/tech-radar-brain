---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-15
---

# Mô hình nhúng Luxical 2.0 nâng cấp tốc độ và đa ngữ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình nhúng Luxical 2.0 nâng cấp tốc độ và đa ngữ]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

[[Radar — Mô hình nhúng Luxical 2.0 nâng cấp tốc độ và đa ngữ|Luxical 2.0]] kết hợp sự linh hoạt của mô hình nhúng [[Radar — Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM|Transformer]] với tốc độ cực nhanh của mô hình túi từ (bag-of-ngrams). Bằng cách gán vector rộng hơn cho các n-gram xuất hiện thường xuyên và tách biệt các [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] đi kèm, [[Radar — Mô hình nhúng Luxical 2.0 nâng cấp tốc độ và đa ngữ|Luxical 2.0]] đạt độ chính xác cao trên các tác vụ tìm kiếm ngữ nghĩa mà vẫn duy trì tốc độ thực thi siêu nhanh trên phần cứng CPU thông thường không cần card đồ họa đắt tiền.

---

## Nguồn (1)
- [[2026-12-15_radar_Luxical_20_Upgraded_Lexical-De|Luxical 2.0: Upgraded Lexical-Dense Embeddings]] · [link](https://arxiv.org/abs/2612.17639) · 📅 Mon, 14 Dec 2026 00:00:00 -0500