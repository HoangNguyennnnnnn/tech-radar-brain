---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-22
status: draft
source_count: 1
---

# Cơ chế Suy thoái Tiến trình Văn bản ở LLM (Drifting và Merging) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cơ chế Suy thoái Tiến trình Văn bản ở LLM (Drifting và Merging)]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Nghiên cứu làm sáng tỏ lý do tại sao LLM đôi khi bị "kẹt" trong các vòng lặp văn bản vô nghĩa khi sinh văn bản dài. Nhóm tác giả chia quá trình suy thoái thành hai hiện tượng toán học: Drifting khiến văn bản rời xa cách nói tự nhiên, và Merging khiến mô hình mất khả năng phân biệt các ngữ cảnh khác nhau. Bằng cách tính toán hai chỉ số này ngay từ prompt đầu vào, nghiên cứu dự đoán chính xác thời điểm mô hình sẽ bị lặp. Từ đó, tác giả đưa ra hàm mục tiêu tinh chỉnh giúp mô hình Llama-3.1-8B kéo dài khả năng sáng tạo văn bản mạch lạc lên gấp 5.5 lần.

---

## Nguồn (1)
- [[2026-12-22_radar_Drifting_and_Merging_The_Dynam|Drifting and Merging: The Dynamics of LLM Degeneration]] · [link](https://arxiv.org/abs/2612.30866) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
