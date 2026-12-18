---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- KVBytePack
- Prompt-Cache Break
- KV-Cache Compression
- KVZ1
- Python SDK
updated: '2026-12-18'
status: draft
source_count: 1
---

# Chẩn đoán sự cố Prompt Cache và nén KV-Cache bằng KVBytePack

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- Ra mắt công cụ KVBytePack (v0.5.0) phát hiện và khắc phục tự động các sự cố ngầm làm giảm tỷ lệ trúng Prompt-Cache về 0%.
- Phân loại 7 mã sự cố phá vỡ cache do sai lệch byte (sắp xếp lại khóa json, thêm timestamp vào byte đầu, trôi sliding window...).
- Tự động sửa chữa 5/6 sự cố phổ biến trên GitHub, phục hồi tỷ lệ hit-rate từ 0% lên 75.81% - 86.88%.
- Tích hợp codec KVZ1 giúp nén tensor KV dạng byte, nâng tỷ lệ nén Zstandard-1 trên Qwen BF16 từ 1.29x lên 1.60x.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Chẩn đoán sự cố Prompt Cache và nén KV-Cache bằng KVBytePack (chi tiết)|Chẩn đoán sự cố Prompt Cache và nén KV-Cache bằng KVBytePack — chi tiết]]

## Nguồn (1)
- [[2026-12-10_radar_KVBytePack_Diagnosing_Byte-Lev|KVBytePack: Diagnosing Byte-Level Prompt-Cache Breaks and Modeling Byte-Exact KV-Cache Compression]] · [link](https://arxiv.org/abs/2612.14019) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Bộ nhớ Agent và quản lý ngữ cảnh Prompt]]