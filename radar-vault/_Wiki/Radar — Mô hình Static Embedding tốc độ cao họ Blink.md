---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-summary]
aliases: ["Blink-8M", "Blink-multilingual-64M", "Blink-code-16M", "Static Embedding", "Sentence Distillation"]
updated: 2026-12-27
status: draft
source_count: 1
---

# Mô hình Static Embedding tốc độ cao họ Blink

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Ra mắt bộ 3 mô hình nhúng tĩnh (static embedding): `blink-8M` (tiếng Anh, 7.7M tham số), `blink-multilingual-64M` (100+ ngôn ngữ, 64M tham số), và `blink-code-16M` (mã nguồn, 16M tham số).
- Biểu diễn văn bản bằng trung bình cộng các vector token; không sử dụng các lớp attention hay feed-forward.
- Tốc độ xử lý nhanh hơn nhiều đơn vị đại lượng (orders of magnitude) so với Transformer encoder.
- Quy trình huấn luyện: Tokenizer tham ăn theo miền -> Khởi tạo bằng PCA/SIF từ giáo viên -> Chắt lọc (distillation) từ Transformer -> Huấn luyện tương phản (contrastive) -> Trung bình hóa mô hình.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình Static Embedding tốc độ cao họ Blink (chi tiết)|Mô hình Static Embedding tốc độ cao họ Blink — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_Blinks_Awakening_A_Recipe_for_|Blink's Awakening: A Recipe for Fast Static Embedding Models]] · [link](https://arxiv.org/abs/2612.40504) · 📅 Sat, 26 Dec 2026 00:00:00 -0500
