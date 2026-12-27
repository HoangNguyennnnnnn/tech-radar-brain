---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["FREELUNCH", "DeepSpeed ZeRO-2", "Post-Training", "Memory Optimization", "AdamW Bug"]
updated: 2026-12-27
status: draft
source_count: 1
---

# Tối ưu hóa Post-Training tham số đầy đủ chọn lọc và sửa lỗi ZeRO-2

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Phát hiện và sửa lỗi phục hồi AdamW nhiều nhóm trên DeepSpeed ZeRO-2 khiến trọng số đóng băng giữ nguyên nhưng bộ nhớ moment bị trôi lệch (lỗi tái kích hoạt giảm 18.884 lần).
- Đóng băng khối transformer giúp giảm 42.92 ms thời gian lan truyền ngược (backward) cho mỗi khối tiền tố bị đóng băng trên mô hình 14B ($R^2=0.9993$).
- Lựa chọn một lần (one-shot selection) tiết kiệm 18.7% thời gian huấn luyện chủ động.
- Giảm 27.3% thời gian lan truyền ngược đoạn cuối trong huấn luyện 14B GRPO thông qua kỹ thuật cooldown.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa Post-Training tham số đầy đủ chọn lọc và sửa lỗi ZeRO-2 (chi tiết)|Tối ưu hóa Post-Training tham số đầy đủ chọn lọc và sửa lỗi ZeRO-2 — chi tiết]]

## Nguồn (1)
- [[2026-12-27_radar_Deconstructing_Selective_Full-|Deconstructing Selective Full-Parameter LLM Post-Training:ZeRO-2 State Integrity, Prefix Cost Laws, and When Static Masks Suffice]] · [link](https://arxiv.org/abs/2612.40610) · 📅 Sat, 26 Dec 2026 00:00:00 -0500
