---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- Optimized RLM
- Context Rot
- Asynchronous REPL
- Direct Preference Optimization
- OOLONG Benchmark
updated: '2026-12-23'
status: draft
source_count: 1
---

# Khắc phục độ trễ và suy giảm ngữ cảnh trong Mô hình Ngôn ngữ Đệ quy

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-23

## Điểm chính

- Khung Optimized RLM giảm 64% độ trễ p95 trên benchmark ngữ cảnh dài OOLONG (từ 919 giây xuống 333 giây) nhờ môi trường REPL bất đồng bộ.
- Áp dụng một vòng huấn luyện Direct Preference Optimization (DPO) giúp tăng độ chính xác GSM8K từ 50% lên 82%, khắc phục hiện tượng "suy giảm ngữ cảnh" (context rot).
- Thực thi bất đồng bộ cho phép song song hóa các cuộc gọi con độc lập, loại bỏ các nút thắt cổ đút tuần tự trong RLM.
- Huấn luyện DPO ngăn chặn hiệu quả hiện tượng quên thảm hại (catastrophic forgetting) các khả năng suy luận chung trong quá trình tinh chỉnh ngữ cảnh dài.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khắc phục độ trễ và suy giảm ngữ cảnh trong Mô hình Ngôn ngữ Đệ quy (chi tiết)|Khắc phục độ trễ và suy giảm ngữ cảnh trong Mô hình Ngôn ngữ Đệ quy — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Optimizing_Latency_and_Mitigat|Optimizing Latency and Mitigating Context Rot in Asynchronous Recursive Language Models]] · [link](https://arxiv.org/abs/2612.31834) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM]]
- [[Radar — Tác động của kỹ thuật xoay đáp án (Option Rotation) trong VLM y tế (chi tiết)]]
- [[Radar — Đổi mới trong Tối ưu hóa Chuỗi Suy luận và Mô hình Diffusion LLM]]