---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["Emotion Recognition in Conversation", "ProCL", "Multimodal ERC", "Action Units", "HDBSCAN", "Qwen3-Embedding"]
updated: 2026-12-18
status: draft
source_count: 1
---

# Nhận dạng Cảm xúc Hội thoại Đa phương thức Bằng Học Tương phản Phân cấp

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-18

## Điểm chính

- Trong bài toán nhận dạng cảm xúc hội thoại (ERC), ngữ cảnh văn bản được làm giàu là tín hiệu chi phối chính, nhưng vai trò của hình ảnh và âm thanh phụ thuộc vào cách đóng khung bài toán.
- Phương pháp phân loại ProCL kết hợp Qwen3-Embedding-8B, LoRA, bộ nhớ cân bằng lớp và gom cụm HDBSCAN để đại diện cho từng cảm xúc.
- Tín hiệu hình ảnh (khuôn mặt) giúp ích nhất cho cách tiếp cận sinh (generative), trong khi tín hiệu âm thanh (giọng nói) ổn định hơn cho cách tiếp cận phân biệt (discriminative).
- ProCL đạt độ chính xác 70.98% và weighted F1 70.85% trên IEMOCAP, vượt qua 5 mô hình cơ sở phân biệt chỉ với 15M tham số huấn luyện (bằng 17.2% so với mô hình sinh).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Nhận dạng Cảm xúc Hội thoại Đa phương thức Bằng Học Tương phản Phân cấp (chi tiết)|Nhận dạng Cảm xúc Hội thoại Đa phương thức Bằng Học Tương phản Phân cấp — chi tiết]]

## Nguồn (1)
- [[2026-12-18_radar_Generative_vs_Embedding-Based_|Generative vs. Embedding-Based Emotion Recognition in Dialogue: The Role of Symbolic Multimodal Cues]] · [link](https://arxiv.org/abs/2612.25920) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
