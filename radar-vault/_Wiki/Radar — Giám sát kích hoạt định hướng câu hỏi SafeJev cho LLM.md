---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- SafeJev-9B
- Activation Monitoring
- Safety Probing
- Knowledge Denial
- Llama-3.3-70B
updated: '2026-12-27'
status: draft
source_count: 1
---

# Giám sát kích hoạt định hướng câu hỏi SafeJev cho LLM

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Mô hình SafeJev-9B nén các kích hoạt của LLM bị đóng băng một lần và chấm điểm một loạt các câu hỏi Có/Không đã qua huấn luyện.
- Đạt AUROC trung bình 0.768 trên 6 tác vụ phát hiện an toàn đối với Llama-3.3-70B (so với 0.692 của probe bằng prompt).
- Đột phá ở khả năng phát hiện "từ chối tri thức" (knowledge denial): đạt AUROC 0.873 so với 0.378 của phương pháp cũ.
- Tốc độ chấm điểm 5 câu hỏi cùng lúc chỉ mất 69.7 ms (so với 320.9 ms khi chạy các lượt riêng biệt).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Giám sát kích hoạt định hướng câu hỏi SafeJev cho LLM (chi tiết)|Giám sát kích hoạt định hướng câu hỏi SafeJev cho LLM — chi tiết]]

## Nguồn (1)
- [[2026-12-26_radar_SafeJev_Toward_Scalable_Monito|SafeJev: Toward Scalable Monitoring through Question-Conditioned Activation Monitoring]] · [link](https://arxiv.org/abs/2612.37326) · 📅 2026-12-25T00:00:00.000Z

## Liên quan
- [[Radar — Ảnh hưởng của Độ Phổ biến Thực thể Đến Hành vi Từ chối Trả lời của LLM]]