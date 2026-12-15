---
aliases:
- Label-Free Corrections
- Embedding Routers
- Decision Models
- Sinkhorn
- Traffic Skewness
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

# Hiệu chỉnh router vector và mô hình ra quyết định không cần nhãn

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- Đề xuất các phương pháp hiệu chỉnh không cần nhãn (label-free corrections) để sửa lỗi các bộ định tuyến vector (embedding routers) vốn bị lệch về một vài lựa chọn phổ biến.
- Phương pháp kNN smoothing giúp tăng ~6 điểm và T3A tăng ~8 điểm độ chính xác trên các bộ mã hóa mở.
- Cảnh báo: Phương pháp cân bằng Sinkhorn gây tác dụng ngược (giảm ~19 điểm) khi lưu lượng truy cập thực tế bị lệch nặng (skewed traffic).
- Khi không biết trước phân phối lưu lượng, việc trừ đi vector nhúng trung bình của truy vấn (mean query [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|embedding]]) là phương án mặc định an toàn nhất.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hiệu chỉnh router vector và mô hình ra quyết định không cần nhãn (chi tiết)|Hiệu chỉnh router vector và mô hình ra quyết định không cần nhãn — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Label-Free_Corrections_for_Emb|Label-Free Corrections for Embedding Routers and Decision Models]] · [link](https://arxiv.org/abs/2612.17661) · 📅 Mon, 14 Dec 2026 00:00:00 -0500