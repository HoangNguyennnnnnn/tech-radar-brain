---
type: note
aliases:
- AutoCache
- KV-Cache Compression
- Qwen3.5-9B
- RULER Benchmark
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
updated: '2026-12-26'
---

# Nén bộ nhớ KV-Cache tự động cho mô hình ngôn ngữ lớn

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-04

## Điểm chính

- Giới thiệu AutoCache, khung tự động tìm kiếm công thức nén và khôi phục bộ nhớ prefix cache cho LLM.
- Đạt tỷ lệ nén KV-cache lên tới 291.1x trên mô hình Qwen3.5-9B với ngữ cảnh 32K (so với 16.0x của phương pháp cơ sở mạnh nhất).
- Hỗ trợ nén cả [[Radar — Tối ưu hóa suy luận và Hiệu năng mô hình|KV-cache]] truyền thống lẫn các trạng thái lặp (recurrent states) trong kiến trúc mô hình hỗn hợp ([[Radar — Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM|hybrid models]]).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Nén bộ nhớ KV-Cache tự động cho mô hình ngôn ngữ lớn (chi tiết)|Nén bộ nhớ KV-Cache tự động cho mô hình ngôn ngữ lớn — chi tiết]]

## Nguồn (1)
- [[2026-12-04_radar_AutoCache_Agentic_Search_for_L|AutoCache: Agentic Search for LLM Prefix Cache Compression]] · [link](https://arxiv.org/abs/2612.03651) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa Hiệu năng và Tài nguyên AI]]
- [[Radar — Tối ưu hóa hiệu năng và Nén mô hình]]
- [[Radar — Tối ưu hóa hiệu năng suy luận LLM và quản lý bộ nhớ cache]]
- [[Radar — Tăng tốc suy luận và quản lý KV Cache cho mô hình ngôn ngữ lớn]]
- [[Nén mô hình ngôn ngữ lớn]]
- [[Radar — Tăng tốc phục vụ LLM — speculative decoding, KV cache, sparse attention]]