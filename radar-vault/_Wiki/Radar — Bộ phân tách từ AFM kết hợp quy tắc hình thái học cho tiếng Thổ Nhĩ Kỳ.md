---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- AFM Tokenizer
- Turkish NLP
- Morphological Tokenization
- Subword Learning
updated: '2026-12-30'
status: draft
source_count: 1
---

# Bộ phân tách từ AFM kết hợp quy tắc hình thái học cho tiếng Thổ Nhĩ Kỳ

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Đề xuất bộ tách từ lai AFM (AdaptiveFreqMorph Tokenizer) dành cho ngôn ngữ phong phú hình thái như tiếng Thổ Nhĩ Kỳ.
- Kết hợp: Giữ nguyên từ toàn thể theo tần suất + Phân đoạn hình thái học tự động (tách hậu tố/âm tiết) + Học subword BPE bằng SentencePiece.
- Thử nghiệm trên tập tin tức TTC4900 (7 lớp): AFM đạt độ chính xác trung bình 89.52% và Macro-F1 89.51%.
- Nhỏ gọn: Chỉ cần từ điển 16.000 token (bằng một nửa kích thước 32.000 token của các mô hình BPE thống kê truyền thống).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Bộ phân tách từ AFM kết hợp quy tắc hình thái học cho tiếng Thổ Nhĩ Kỳ (chi tiết)|Bộ phân tách từ AFM kết hợp quy tắc hình thái học cho tiếng Thổ Nhĩ Kỳ — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_An_Optimized_Tokenization_Meth|An Optimized Tokenization Method for Turkish Based on Frequency and Morphological Rules]] · [link](https://arxiv.org/abs/2612.32311) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình MoganOCR-TR và bộ đánh giá OCR tiếng Thổ Nhĩ Kỳ TurkishOCR-Bench]]