---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- CarryKV
- Latent Image Alignment
- CLASP
- Multi-Label Text Classification
- Crosslingual VQA
updated: '2026-12-09'
status: draft
source_count: 3
---

# Cơ chế Bộ nhớ và Chuyển giao Đa ngôn ngữ trong Mô hình Ngôn ngữ

> 🔬 Nghiên cứu · 3 nguồn · 🗓 🆕 Mới 2026-12-09

## Điểm chính

- Kỹ thuật CarryKV giữ lại và định vị lại trạng thái Key-Value (KV) của ngữ cảnh gốc, đạt tỉ lệ khôi phục quan hệ thực thể 80,3% trên NatRel mà không cần huấn luyện lại.
- Latent Image Alignment (LIA) căn chỉnh trạng thái ẩn của token hình ảnh giữa các ngôn ngữ ít tài nguyên và nhiều tài nguyên, tăng trung bình 5,9% độ chính xác VQA.
- Phương pháp CLASP áp dụng học chương trình (curriculum learning) kết hợp điền từ đối kháng (adversarial cloze) giúp nâng cao hiệu năng phân loại văn bản cực hạn (ZXMTC).
- LIA giúp cải thiện lên tới 28% độ chính xác trả lời câu hỏi thị giác cho các ngôn ngữ nghèo tài nguyên nhất mà không cần nhãn chuẩn.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Cơ chế Bộ nhớ và Chuyển giao Đa ngôn ngữ trong Mô hình Ngôn ngữ (chi tiết)|Cơ chế Bộ nhớ và Chuyển giao Đa ngôn ngữ trong Mô hình Ngôn ngữ — chi tiết]]

## Nguồn (3)
- [[2026-12-09_radar_Self-Guided_Unsupervised_Contr|Self-Guided Unsupervised Contrastive Learning for Extreme Zero-Shot Text Classification]] · [link](https://arxiv.org/abs/2612.12803) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Same_Text_Different_Bindings_R|Same Text, Different Bindings: Relational Memory in Contextualized KV States]] · [link](https://arxiv.org/abs/2612.12618) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Label-Free_Crosslingual_Alignm|Label-Free Crosslingual Alignment for Visual Question Answering]] · [link](https://arxiv.org/abs/2612.12195) · 📅 Wed, 09 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Điều chỉnh Độ đa dạng Ảnh trong Tinh chỉnh Mô hình Sinh]]
- [[Radar — Kiến trúc mô hình ngôn ngữ — linear attention, bảng n-gram, RoPE, residual]]
- [[Radar — Xử lý Ngôn ngữ Tự nhiên và Biểu diễn Tri thức]]