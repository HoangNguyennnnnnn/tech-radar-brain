---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- puq code
- Kev
- Jev
- MedDecisionBench
- Qwen3.5
- Mô hình quyết định phân biệt
updated: '2026-12-23'
status: draft
source_count: 3
---

# Mô hình quyết định phân biệt và tối ưu chi phí token cho AI Agent

> 🔬 Nghiên cứu · 3 nguồn · 🗓 🆕 Mới 2026-12-09

## Điểm chính

- Các bước quyết định mang tính lựa chọn (chọn công cụ, kiểm tra an toàn) trong agent thường tốn chi phí phát sinh token vô ích do mô hình ngôn ngữ phải sinh văn bản rồi mới phân tích ngược lại.
- Tối ưu hoá phần bộ khung (harness) giúp puq code giảm tới 51% chi phí trên Claude Opus 5.5 và 28% trên Sonnet 5.5.
- Dòng mô hình quyết định Kev (dựa trên Qwen3.5/3.8, kích thước từ 0.8B đến 27B) cho phép tự huấn luyện và chạy local để thay thế các mô hình thương mại.
- Mô hình phân biệt Jev đạt độ chính xác 0.758 trên benchmark y tế MedDecisionBench (so với 0.790 của LLM sinh gpt-5.6-sol) nhưng rẻ hơn 228 lần và có độ trễ thấp hơn 10 lần.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình quyết định phân biệt và tối ưu chi phí token cho AI Agent (chi tiết)|Mô hình quyết định phân biệt và tối ưu chi phí token cho AI Agent — chi tiết]]

## Nguồn (3)
- [[2026-12-09_radar_Where_the_Tokens_Go_Decision_M|Where the Tokens Go: Decision Models and Harness Optimizations in a Production Coding Agent]] · [link](https://arxiv.org/abs/2612.11850) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_jaredpalmerkev|jaredpalmer/kev]] · [link](https://github.com/jaredpalmer/kev)
- [[2026-12-09_radar_Where_Decisions_End_and_Genera|Where Decisions End and Generation Begins: Discriminative Decision Primitives for Medical Agents]] · [link](https://arxiv.org/abs/2612.11744) · 📅 Wed, 09 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mở rộng quy mô và kiến trúc phối hợp Multi-Agent theo hướng tổ chức]]
- [[Radar — Khắc phục định kiến vị trí trong mô hình ra quyết định với Rev]]
- [[Radar — Phát triển và Triển khai Mô hình Ngôn ngữ Cục bộ (Local LLM)]]
- [[Radar — Ứng dụng Mô hình Ngôn ngữ và Đánh giá AI trong Y tế (chi tiết)]]
- [[Radar — Xây dựng ngữ liệu tiền huấn luyện đa phương thức y sinh từ PubMed Central]]
- [[Radar — Mở rộng Hệ sinh thái Mô hình Nguồn mở Qwen4]]