---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Predictive Sparse Attention
- PSA
- KV Cache
- Long-Context LLM
- Gemma 4 31B
updated: '2026-12-31'
status: draft
source_count: 1
---

# Tối ưu hóa bộ nhớ KV Cache bằng kỹ thuật dự đoán Key trước Query

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Kỹ thuật Predictive Sparse Attention (PSA) dự đoán Key cần lấy trước khi có Query, đưa việc tìm kiếm ra khỏi chuỗi thực thi găng.
- Sử dụng điểm chú ý pre-softmax của lớp trước để dự đoán lớp tiếp theo, cho phép GPU đọc trước (prefetch) Key từ bộ nhớ host (RAM).
- Áp dụng trên Gemma 4 31B ngữ cảnh 32K đạt tốc độ giải mã gấp 1.6 lần so với Dense Attention lưu cache trên GPU H100.
- Giữ nguyên trọng số gốc của LLM, duy trì điểm đánh giá trên RULER và HELMET trong khoảng lệch 1.2 điểm.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa bộ nhớ KV Cache bằng kỹ thuật dự đoán Key trước Query (chi tiết)|Tối ưu hóa bộ nhớ KV Cache bằng kỹ thuật dự đoán Key trước Query — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_Keys_Before_Queries_Predicting|Keys Before Queries: Predicting Key Importance for Long-Context LLM Inference]] · [link](https://arxiv.org/abs/2612.40067) · 📅 Sat, 26 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa hiệu năng huấn luyện và phục vụ mô hình Transformer và Agent]]
- [[Radar — Tối ưu hoá Suy luận và Giải mã Dự đoán (Speculative Decoding)]]
- [[Radar — Tối ưu hóa hiệu năng suy luận LLM và quản lý bộ nhớ cache]]
- [[Radar — Cơ chế Async Attention tăng tốc giải mã LLM ngữ cảnh dài]]