---
aliases:
- Gradient Skill Decomposition
- Persona Prompting
- CIFR
- CA-VAL
- Credit Assignment
- RLVR
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-21'
---

# Học Liên tục, Tinh chỉnh và Alignment cho LLM

> 🔬 Nghiên cứu · 3 nguồn · 🗓 🆕 Mới 2026-12-21

## Điểm chính

- Phương pháp Gradient Skill Decomposition (GSD) ánh xạ kỹ năng do con người định nghĩa vào không gian tham số LLM, cải thiện tới 18% độ chính xác khi học liên tục (continual learning).
- CIFR ứng dụng học tăng cường (RL) giúp mô hình persona chống rò rỉ định kiến từ nhân vật không liên quan (giảm tỷ lệ dịch chuyển quyết định từ 23.4% xuống 6.1%).
- Benchmark CA-VAL tiết lộ các tín hiệu gán tín nhiệm tự dẫn xuất từ chính LLM (entropy, OPSD, belief probe) chưa đủ độ tin cậy để đánh giá từng bước [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|suy luận toán]] học.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Học Liên tục, Tinh chỉnh và Alignment cho LLM (chi tiết)|Học Liên tục, Tinh chỉnh và Alignment cho LLM — chi tiết]]

## Nguồn (3)
- [[2026-12-17_radar_CIFR_Reinforcing_Persona_Robus|CIFR: Reinforcing Persona Robustness and Fidelity]] · [link](https://arxiv.org/abs/2612.23695) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_CA-VAL_Can_Language_Models_The|CA-VAL: Can Language Models Themselves Provide Reliable Step-Level Credit Assignment Signals?]] · [link](https://arxiv.org/abs/2612.23691) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Aligning_Human_and_Machine_Ski|Aligning Human and Machine Skills for Continual Learning]] · [link](https://arxiv.org/abs/2612.23431) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung Hiệu chỉnh Độ Tin cậy C2Align Cho LLM Agent Trong Dự đoán Lâm sàng]]
- [[Radar — Tiêu chuẩn hóa đánh giá và cải tiến quy trình tinh chỉnh học tăng cường cho LLM]]
- [[Radar — Quy trình Huấn luyện và Chưng cất Hậu Huấn luyện cho LLM]]