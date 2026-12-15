---
aliases:
- MinCPSD
- Black-Box Distillation
- Thinking Models
- On-Policy Self-Distillation
- Trajectory Diagnosis
- Qwen3
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-12-15'
---

# Chắt lọc mô hình suy luận từ Black-Box bằng MinCPSD

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- MinCPSD giúp chắt lọc năng lực suy luận từ các mô hình thương mại đóng (black-box, không cung cấp logit hay chuỗi suy luận nội bộ) sang mô hình học sinh.
- Biến mô hình giáo viên hộp đen thành một chuyên gia chẩn đoán quỹ đạo (trajectory diagnostician): đọc [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|chuỗi suy luận]] lỗi của học sinh và chỉ ra chính xác bước bắt đầu sai.
- Mô hình học sinh được điều kiện hóa bằng lời gợi ý không tiết lộ đáp án (non-spoiling guidance) để tự thực hiện lại quá trình suy luận (on-policy rollout).
- Giúp Qwen3-4B tăng chỉ số pass@4 trên AIME/HMMT từ 2 lên 13/41 bài toán, vượt trội hoàn toàn so với SFT truyền thống hay OPSD toàn bộ lời giải.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Chắt lọc mô hình suy luận từ Black-Box bằng MinCPSD (chi tiết)|Chắt lọc mô hình suy luận từ Black-Box bằng MinCPSD — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_MinCPSD_Distillation_of_a_Blac|MinCPSD: Distillation of a Black-Box Model into a Thinking Model with Minimal Contrastive On-Policy Self-Distillation]] · [link](https://arxiv.org/abs/2612.17933) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Học máy áp dụng cho Khoa học Tự nhiên và Kỹ thuật]]