---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-15
---

# Semantic Lenia và hiện tượng thoái hóa tự hồi quy ở LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Semantic Lenia và hiện tượng thoái hóa tự hồi quy ở LLM]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Khi tạo văn bản dài, độ hỗn loạn chú ý (attention entropy) của LLM có xu hướng giảm dần và nhạy cảm Fisher bị sụt giảm ngắt quãng. [[Radar — Semantic Lenia và hiện tượng thoái hóa tự hồi quy ở LLM|Semantic Lenia]] can thiệp vào quá trình giải mã bằng cách thêm một lực đẩy khi mô hình có xu hướng lặp lại các ý cũ. Phân tích toán học cho thấy việc loại bỏ lực đẩy sẽ làm hệ thống rơi vào điểm cố định (lặp từ vô hạn), trong khi duy trì lực đẩy hợp lý giữ cho mô hình tiếp tục sinh ra các cấu trúc từ vựng mới với độ đa dạng cao.

---

## Nguồn (1)
- [[2026-12-15_radar_Temporal_Dynamics_of_Semantic_|Temporal Dynamics of Semantic Lenia: From Autoregressive Senescence in Large Language Models to Certified Positive-Entropy Invariant Subsystems]] · [link](https://arxiv.org/abs/2612.17946) · 📅 Mon, 14 Dec 2026 00:00:00 -0500