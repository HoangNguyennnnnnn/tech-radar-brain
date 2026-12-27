---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- ReSink
- Hybrid LLMs
- Attention Sinks
- Linear Recurrence
- Softmax Attention
- KV-Cache Evictions
updated: '2026-12-27'
status: draft
source_count: 1
---

# Khôi phục Attention Sink cho mô hình ngôn ngữ lai Hybrid LLM

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-23

## Điểm chính

- Các mô hình ngôn ngữ lai (interleaving linear recurrence và softmax attention) bị rơi vào lặp từ nghiêm trọng khi giải phóng KV-cache cũ nhưng vẫn giữ trạng thái tuần hoàn (recurrent state).
- Trạng thái tuyến tính ban đầu bằng 0 là điều kiện bắt buộc để mô hình ánh xạ từ ranh giới thành một "Attention Sink" (phím chìm) có giá trị non-zero.
- Giải pháp ReSink đánh giá lại duy nhất token ranh giới từ trạng thái tuyến tính bằng 0 trong khi vẫn chuyển trạng thái tiền tố cho các token tiếp theo.
- ReSink không tốn thêm bộ nhớ KV slot, không cần token đặc biệt và chỉ phát sinh dưới 0,7% độ trễ overhead.
- Giữ vững Perplexity ổn định và sinh văn bản không lặp đoạn lên tới 1 triệu token trên các vLLM và SGLang không sửa đổi.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khôi phục Attention Sink cho mô hình ngôn ngữ lai Hybrid LLM (chi tiết)|Khôi phục Attention Sink cho mô hình ngôn ngữ lai Hybrid LLM — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_ReSink_Why_Retaining_Recurrent|ReSink: Why Retaining Recurrent State Breaks Attention Sinks in Hybrid LLM]] · [link](https://arxiv.org/abs/2612.32186) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Điều hướng khái niệm qua trạng thái lặp Hybrid Steering trong LLM]]
- [[Radar — Tăng tốc suy luận và quản lý KV Cache cho mô hình ngôn ngữ lớn (chi tiết)]]
- [[Radar — Cơ chế Async Attention tăng tốc giải mã LLM ngữ cảnh dài]]
- [[Radar — Tăng tốc suy luận và quản lý KV Cache cho mô hình ngôn ngữ lớn]]