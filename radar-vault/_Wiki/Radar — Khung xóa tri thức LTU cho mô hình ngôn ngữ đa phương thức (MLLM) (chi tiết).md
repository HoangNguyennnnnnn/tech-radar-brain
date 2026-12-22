---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-22
---

# Khung xóa tri thức LTU cho mô hình ngôn ngữ đa phương thức (MLLM) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung xóa tri thức LTU cho mô hình ngôn ngữ đa phương thức (MLLM)]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Xóa dữ liệu khỏi mô hình AI (Machine Unlearning) là yêu cầu cấp thiết để tuân thủ quyền riêng tư và loại bỏ thông tin độc hại. Tuy nhiên, các kỹ thuật cũ trên mô hình đa phương thức (MLLM) thường tốn kém vì phải dùng dữ liệu đối chứng hoặc mô hình phụ. [[Radar — Khung xóa tri thức LTU cho mô hình ngôn ngữ đa phương thức (MLLM)|LTU]] giải quyết vấn đề bằng cách tính toán nhanh các token chịu trách nhiệm lưu giữ thông tin cần xóa và điều chỉnh trực tiếp các token đó. Kỹ thuật này giúp xóa sạch tri thức nhạy cảm (cả dạng hình ảnh lẫn văn bản) một cách nhanh chóng mà không làm ảnh hưởng đến trí thông minh chung của mô hình.

---

## Nguồn (1)
- [[2026-12-22_radar_Linear_Token_Unlearning_A_Zero|Linear Token Unlearning: A Zero-Dependency Framework for Multimodal LLM Unlearning]] · [link](https://arxiv.org/abs/2612.30720) · 📅 Mon, 21 Dec 2026 00:00:00 -0500