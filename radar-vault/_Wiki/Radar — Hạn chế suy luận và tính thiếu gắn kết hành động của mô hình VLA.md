---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Vision-Language-Action
- $\pi_{0.5}$
- LIBERO
- REnF
- VLATS
- NavSIM
updated: '2026-12-27'
status: draft
source_count: 2
---

# Hạn chế suy luận và tính thiếu gắn kết hành động của mô hình VLA

> 🔬 Nghiên cứu · 2 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Nghiên cứu trên $\pi_{0.5}$ (10,059 tập dữ liệu) cho thấy mô hình VLA chỉ chọn hành động đã học trước đó thay vì thực sự hiểu chỉ thị ngôn ngữ hoặc tổng quát hóa sang vị trí vật thể mới.
- Trong tự lái, token suy luận (reasoning tokens) của VLA thường bị mô hình bỏ qua hoàn toàn trong các tình huống lái xe bình thường và cả tình huống ngoại lệ (OOD).
- Khung REnF ép buộc mô hình tuân thủ token suy luận trong khi bộ chấm điểm VLATS giúp phát hiện và ngăn chặn các suy luận ảo giác (hallucinations).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạn chế suy luận và tính thiếu gắn kết hành động của mô hình VLA (chi tiết)|Hạn chế suy luận và tính thiếu gắn kết hành động của mô hình VLA — chi tiết]]

## Nguồn (2)
- [[2026-12-23_radar_Instruction_Following_or_Behav|Instruction Following or Behavior Selection? An Empirical Study of $\pi_{0.5}$ on LIBERO]] · [link](https://arxiv.org/abs/2612.32277) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Does_Reasoning_Autonomously_Dr|Does Reasoning Autonomously Drive? Enforcing Reasoning In VLAs with REnF]] · [link](https://arxiv.org/abs/2612.31971) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình Vision-Language-Action và chiến lược thao tác robot]]
- [[Radar — Mô hình Vision-Language-Action và cơ chế bộ nhớ]]
- [[Radar — Công nghệ Lái xe Tự động và Hệ thống VLA (chi tiết)]]