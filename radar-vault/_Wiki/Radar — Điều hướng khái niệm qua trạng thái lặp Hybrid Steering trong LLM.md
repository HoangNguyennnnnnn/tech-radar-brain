---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Hybrid Steering
- HyS
- Activation Steering
- Recurrent States
- Concept Control
updated: '2026-12-27'
status: draft
source_count: 1
---

# Điều hướng khái niệm qua trạng thái lặp Hybrid Steering trong LLM

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Đề xuất Hybrid Steering (HyS) can thiệp vào ma trận trạng thái lặp (recurrent state) của các mô hình hybrid thay vì luồng phần dư (residual stream).
- Giới thiệu cơ chế kẹp (clamp) dựa trên quy tắc delta để giữ ổn định phép chiếu trạng thái trên các hướng Key dẫn đầu qua nhiều token.
- HyS cho phép kết hợp tới 5 khái niệm đồng thời mà không cần tinh chỉnh lại từng tập con.
- Đạt tính chọn lọc cao: Khi thay đổi ngôn ngữ câu trả lời, HyS đổi ngôn ngữ phần văn bản diễn giải nhưng giữ nguyên mã nguồn sinh ra.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Điều hướng khái niệm qua trạng thái lặp Hybrid Steering trong LLM (chi tiết)|Điều hướng khái niệm qua trạng thái lặp Hybrid Steering trong LLM — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Beyond_the_Residual_Stream_Con|Beyond the Residual Stream: Concept Steering through Recurrent States]] · [link](https://arxiv.org/abs/2612.32584) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khả năng nhận biết và điều kiện hóa vector can thiệp (Injected Concepts)]]
- [[Radar — Khôi phục Attention Sink cho mô hình ngôn ngữ lai Hybrid LLM]]
- [[Radar — Khôi phục Attention Sink cho mô hình ngôn ngữ lai Hybrid LLM (chi tiết)]]