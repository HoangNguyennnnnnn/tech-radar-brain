---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- MANTA
- Context Compression
- Matryoshka Tokens
- Elastic Allocator
updated: '2026-12-27'
status: draft
source_count: 1
---

# MANTA: Nén ngữ cảnh thích ứng thông tin bằng Matryoshka Tokens

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Đề xuất khái niệm "Phân bổ tối thiểu đủ" (minimal sufficient allocation): tự động tăng dung lượng nén cho đoạn văn bản giàu thông tin và giảm cho đoạn dư thừa.
- Xây dựng hệ thống MANTA gồm 2 thành phần: Matryoshka tokens (biểu diễn lồng nhau) và Elastic Allocator (bộ phân bổ co giãn theo mức chịu lỗi tolerance).
- Tỷ lệ nén có thể điều khiển liên tục ngay tại thời điểm suy luận (inference-time).
- Cải thiện điểm token-F1 trung bình thêm 9.3% trong miền và 5.4% ngoài miền so với các phương pháp nén cố định mạnh nhất.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — MANTA- Nén ngữ cảnh thích ứng thông tin bằng Matryoshka Tokens (chi tiết)|MANTA: Nén ngữ cảnh thích ứng thông tin bằng Matryoshka Tokens — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_MANTA_Information-Adaptive_Con|MANTA: Information-Adaptive Context Compression via Matryoshka Tokens and Tolerance-Conditioned Allocation]] · [link](https://arxiv.org/abs/2612.32455) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Các mô hình nền tảng tổng hợp dữ liệu và xử lý tín hiệu chuyên biệt (chi tiết)]]