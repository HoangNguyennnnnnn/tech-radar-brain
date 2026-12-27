---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-27
status: draft
source_count: 1
---

# Tối ưu hóa bộ nhớ KV Cache bằng kỹ thuật dự đoán Key trước Query — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa bộ nhớ KV Cache bằng kỹ thuật dự đoán Key trước Query]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Băng thông bộ nhớ KV Cache là điểm nghẽn chính trong suy luận LLM ngữ cảnh dài. PSA giải quyết vấn đề bằng cách huấn luyện các bộ dự đoán nhỏ trên cửa sổ 16K token (tổng quát hóa lên 128K token) để đoán trước các Key quan trọng ở lớp $l+1$ dựa trên dữ liệu lớp $l$. Việc này cho phép đẩy KV Cache ra bộ nhớ hệ thống (Host RAM) và prefetch về GPU song song với quá trình tính toán, mang lại tốc độ vượt trội mà không cần nâng cấp GPU VRAM.

---

## Nguồn (1)
- [[2026-12-27_radar_Keys_Before_Queries_Predicting|Keys Before Queries: Predicting Key Importance for Long-Context LLM Inference]] · [link](https://arxiv.org/abs/2612.40067) · 📅 Sat, 26 Dec 2026 00:00:00 -0500
