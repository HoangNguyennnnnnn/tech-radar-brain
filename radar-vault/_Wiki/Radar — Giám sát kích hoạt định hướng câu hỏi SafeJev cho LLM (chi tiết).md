---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-27
status: draft
source_count: 1
---

# Giám sát kích hoạt định hướng câu hỏi SafeJev cho LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giám sát kích hoạt định hướng câu hỏi SafeJev cho LLM]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

SafeJev giải quyết bài toán chi phí tính toán khi phải chạy nhiều bộ giám sát an toàn (safety monitors) trên cùng một văn bản đầu ra của LLM. Bằng cách trích xuất và nén vector kích hoạt (activation) của mô hình mục tiêu một lần duy nhất, SafeJev có thể kiểm tra đồng thời nhiều quy tắc an toàn với độ chính xác cao và độ trễ cực thấp (chỉ thêm 1.2 ms vào thời gian forward pass của mô hình 70B).

---

## Nguồn (1)
- [[2026-12-26_radar_SafeJev_Toward_Scalable_Monito|SafeJev: Toward Scalable Monitoring through Question-Conditioned Activation Monitoring]] · [link](https://arxiv.org/abs/2612.37326) · 📅 2026-12-25T00:00:00.000Z
