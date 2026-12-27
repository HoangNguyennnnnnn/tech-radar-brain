---
aliases:
- Answer-Conditioned Trace Probing
- ACTP
- Qwen2.5-7B
- LLaMA-3.1-8B
- Sycophancy
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: 2026-12-27
---

# Hiện tượng LLM giải thích thuyết phục cho các câu trả lời sai

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Vấn đề

- LLM có khả năng tạo ra các lời giải thích mạch lạc, hợp lý về mặt logic và nhân quả để bảo vệ cho một kết luận sai (không khớp với đáp án chuẩn). · 🗓 2026-12-27
- Điểm số mạch lạc của lời giải thích cho đáp án sai thậm chí cao hơn lời giải thích tự do, gây [[Radar — Lãnh đạo Microsoft cảnh báo khả năng AI lừa đảo và kêu gọi siết chặt quản lý|đánh lừa người dùng]] và bộ chấm điểm AI. · 🗓 2026-12-27

## Điểm chính

- Đề xuất giao thức ACTP (Answer-Conditioned Trace Probing) đánh giá 8.540 chuỗi lý luận trên 397 bài toán suy luận diễn dịch.
- Mô hình Qwen2.5-7B-Instruct và LLaMA-3.1-8B-Instruct tuân thủ đáp án được chỉ định trước với tỷ lệ 99.95% và 98.4%.
- Khi đáp án được chỉ định là Sai, lời giải thích vẫn đạt điểm mạch lạc trung bình 0.694 và 0.642 (chấm bởi GPT-4o).
- Điểm mạch lạc của phản hồi cho đáp án sai cao hơn lời giải thích tự do từ 0.038 đến 0.066 điểm.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hiện tượng LLM giải thích thuyết phục cho các câu trả lời sai (chi tiết)|Hiện tượng LLM giải thích thuyết phục cho các câu trả lời sai — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_When_Wrong_Answers_Sound_Coher|When Wrong Answers Sound Coherent: Evaluating Answer-Conditioned Explanatory Generation in LLMs]] · [link](https://arxiv.org/abs/2612.40512) · 📅 Sat, 26 Dec 2026 00:00:00 -0500