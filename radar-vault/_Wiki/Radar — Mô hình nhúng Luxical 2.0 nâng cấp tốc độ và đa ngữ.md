---
aliases:
- Luxical 2.0
- Luxical-Two
- Lexical-Dense Embeddings
- Subword Tokenization
- Multilingual Embeddings
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: 2026-12-15
---

# Mô hình nhúng Luxical 2.0 nâng cấp tốc độ và đa ngữ

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- Ra mắt Luxical 2.0 (mô hình Luxical-Two) mở rộng năng lực xử lý đa ngôn ngữ, mã nguồn và văn bản kỹ thuật.
- Chuyển sang môi trường PyTorch duy nhất và tối ưu hóa bộ tách từ subword, giúp tăng thông lượng xử lý trên CPU lên hơn 60%.
- Giới thiệu bảng nhúng n-gram thưa theo khối nhận biết tần suất (frequency-aware block-sparse [[Radar — Kiến trúc mô hình ngôn ngữ — linear attention, bảng n-gram, RoPE, residual|n-gram embedding]] tables) giúp phân bổ tham số tối ưu.
- Kết hợp chắt lọc kiến thức từ 4 mô hình giáo viên khổng lồ để truyền tải tri thức ngữ nghĩa vào một mô hình cực nhẹ chạy được trên CPU phổ thông.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình nhúng Luxical 2.0 nâng cấp tốc độ và đa ngữ (chi tiết)|Mô hình nhúng Luxical 2.0 nâng cấp tốc độ và đa ngữ — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Luxical_20_Upgraded_Lexical-De|Luxical 2.0: Upgraded Lexical-Dense Embeddings]] · [link](https://arxiv.org/abs/2612.17639) · 📅 Mon, 14 Dec 2026 00:00:00 -0500