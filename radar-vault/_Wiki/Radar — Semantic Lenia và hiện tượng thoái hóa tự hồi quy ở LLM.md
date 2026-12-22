---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Semantic Lenia
- Autoregressive Senescence
- KV-Cache Decay
- Fisher Sensitivity
- Dynamic Logits
updated: '2026-12-22'
status: draft
source_count: 1
---

# Semantic Lenia và hiện tượng thoái hóa tự hồi quy ở LLM

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- Nghiên cứu hiện tượng "thoái hóa tự hồi quy" (autoregressive senescence) làm LLM lặp từ khi bộ nhớ KV-cache tăng lên trong văn bản dài.
- Giới thiệu Semantic Lenia: cơ chế phản hồi vòng kín đơn thức điều chỉnh logits kết hợp giữa lực hút mục tiêu và trần đẩy (repulsive ceiling).
- Trần đẩy giúp trì hoãn hiện tượng lặp chuỗi 4-gram từ 3.0x đến 5.5x trên các mô hình Llama-3.1-8B và 70B.
- Chứng minh sự tồn tại của hệ thống móng ngựa hỗn loạn (chaotic horseshoe) bảo toàn độ hỗn loạn thông tin tích cực.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Semantic Lenia và hiện tượng thoái hóa tự hồi quy ở LLM (chi tiết)|Semantic Lenia và hiện tượng thoái hóa tự hồi quy ở LLM — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Temporal_Dynamics_of_Semantic_|Temporal Dynamics of Semantic Lenia: From Autoregressive Senescence in Large Language Models to Certified Positive-Entropy Invariant Subsystems]] · [link](https://arxiv.org/abs/2612.17946) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Cơ chế Suy thoái Tiến trình Văn bản ở LLM (Drifting và Merging)]]