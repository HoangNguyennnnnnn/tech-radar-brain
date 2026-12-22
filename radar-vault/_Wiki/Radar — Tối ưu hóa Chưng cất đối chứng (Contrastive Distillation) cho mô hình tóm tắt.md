---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Contrastive Distillation
- Dialogue Summarization
- BART-Base
- Qwen2.5-0.5B
- Encoder-Decoder
- Decoder-Only
updated: '2026-12-22'
status: draft
source_count: 1
---

# Tối ưu hóa Chưng cất đối chứng (Contrastive Distillation) cho mô hình tóm tắt

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- Hiệu quả của chưng cất đối chứng từ LLM thầy sang các mô hình ngôn ngữ nhỏ phụ thuộc lớn vào tài nguyên huấn luyện và kiến trúc mô hình học sinh.
- Phương pháp học đối chứng chỉ thể hiện ưu thế vượt trội so với tinh chỉnh chuẩn (standard finetuning) khi có đủ khối lượng dữ liệu và thời gian huấn luyện.
- Học đối chứng chấp nhận đánh đổi sự trùng lặp từ vựng để lấy sự cải thiện về chất lượng ngữ nghĩa.
- Mô hình học sinh chỉ mã hóa (Decoder-only như Qwen2.5-0.5B) có độ nhạy khác biệt với mục tiêu đối chứng so với mô hình Encoder-Decoder (như BART-Base).
- Các biến thể biên (margin variants) đạt hiệu suất cạnh tranh trên các chỉ số tính mạch lạc, BERTScore và tính nhất quán nhưng không tạo ra sự nâng cấp toàn diện trên mô hình Decoder-only.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa Chưng cất đối chứng (Contrastive Distillation) cho mô hình tóm tắt (chi tiết)|Tối ưu hóa Chưng cất đối chứng (Contrastive Distillation) cho mô hình tóm tắt — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_When_Does_Contrastive_Distilla|When Does Contrastive Distillation Help? Contrastive Learning Strategy and Student Architecture in Dialogue Summarization]] · [link](https://arxiv.org/abs/2612.30771) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Phương pháp Tạo Dữ liệu Tổng hợp và Tinh chỉnh Mô hình Ngôn ngữ]]
- [[Radar — Khả năng kích hoạt kiến thức văn hóa qua ẩn dụ văn học Ba Tư]]
- [[Radar — Hệ thống Gợi ý và Giảm thiểu Định kiến trong Học máy]]