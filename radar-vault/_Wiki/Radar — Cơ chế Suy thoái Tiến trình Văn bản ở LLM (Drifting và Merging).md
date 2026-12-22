---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Degeneration
- Text Collapse
- Drifting
- Merging
- Collapse Time
- Llama-3.1-8B
updated: '2026-12-22'
status: draft
source_count: 1
---

# Cơ chế Suy thoái Tiến trình Văn bản ở LLM (Drifting và Merging)

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- Giải thích hiện tượng suy thoái văn bản (văn bản lặp lại, vô nghĩa, mất định hướng) ở LLM qua hai tác động tự hồi quy: Drifting (lệch khỏi phân phối ngôn ngữ tự nhiên) và Merging (các dự đoán từ các lịch sử khác nhau trở nên giống nhau).
- Định nghĩa "thời gian sụp đổ" (collapse time) để đo thời điểm văn bản bắt đầu rơi vào vòng lặp vô tận.
- Mô hình hồi quy sử dụng hai mốc thời gian $\tau_{\mathrm{drift}}$ và $\tau_{\mathrm{merge}}$ giải thích tới 93.8% biến thiên của thời gian sụp đổ trên 16 mô hình và 5 bộ dữ liệu.
- Đề xuất mục tiêu tinh chỉnh mới giúp tăng mốc $\tau_{\mathrm{merge}}$.
- Áp dụng phương pháp mới giúp tăng thời gian sụp đổ trung bình của Llama-3.1-8B lên gấp 5.52 lần mà không cần thêm dữ liệu huấn luyện.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Cơ chế Suy thoái Tiến trình Văn bản ở LLM (Drifting và Merging) (chi tiết)|Cơ chế Suy thoái Tiến trình Văn bản ở LLM (Drifting và Merging) — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Drifting_and_Merging_The_Dynam|Drifting and Merging: The Dynamics of LLM Degeneration]] · [link](https://arxiv.org/abs/2612.30866) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Semantic Lenia và hiện tượng thoái hóa tự hồi quy ở LLM]]