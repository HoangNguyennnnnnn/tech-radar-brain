---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-21
---

# Lập kế hoạch POMDP trực tuyến bằng giải thuật Vec-DESPOT — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Lập kế hoạch POMDP trực tuyến bằng giải thuật Vec-DESPOT]] · 1 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Quá trình quyết định Markov quan sát được một phần (POMDP) giúp robot lập kế hoạch tốt dưới các bất định thực tế, nhưng chi phí tính toán trực tuyến (online search) lại cực kỳ đắt đỏ. [[Radar — Lập kế hoạch POMDP trực tuyến bằng giải thuật Vec-DESPOT|Vec-DESPOT]] giải quyết triệt để vấn đề này bằng cách tận dụng sức mạnh tính toán song song SIMD trên CPU thông thường. Nhờ đóng gói trạng thái/quan sát thành các từ máy (machine words) và xử lý chuyển trạng thái bằng phép toán bit, [[Radar — Lập kế hoạch POMDP trực tuyến bằng giải thuật Vec-DESPOT|Vec-DESPOT]] đạt được phần thưởng tích lũy vượt trội so với các phương pháp trước đó trong khoảng thời gian khắt khe 0.1s, tạo bước tiến lớn cho robot cần phản xạ nhanh.

---

## Nguồn (1)
- [[2026-12-16_radar_Vec-DESPOT_Vectorized_Belief-T|Vec-DESPOT: Vectorized Belief-Tree Search on CPUs for Online POMDP Planning]] · [link](https://arxiv.org/abs/2612.19910) · 📅 Tue, 15 Dec 2026 00:00:00 -0500