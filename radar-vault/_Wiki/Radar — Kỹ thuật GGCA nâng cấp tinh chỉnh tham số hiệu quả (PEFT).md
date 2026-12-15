---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Planeswalkers
- GGCA
- PEFT
- LoRA
- Subspace Reachability
- Grassmannian Orbit
updated: '2026-12-15'
status: draft
source_count: 1
---

# Kỹ thuật GGCA nâng cấp tinh chỉnh tham số hiệu quả (PEFT)

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- Giới thiệu Grassmannian Gain-Core Adapters (GGCA) giải quyết bài toán "khả năng chạm tới của không gian con" (subspace reachability) trong tinh chỉnh hiệu quả (PEFT).
- Khắc phục hạn chế của LoRA (không gian con bị cố định hoặc chi phí bộ nhớ cao khi giải phóng không gian ra).
- GGCA làm biến đổi không gian con đóng băng bằng một toán tử đường chéo cộng hạng thấp, di chuyển không gian đầu ra dọc theo quỹ đạo Grassmannian $n-1$ chiều.
- Đạt hiệu suất cao trên các mô hình tới 14B tham số trong các bài toán thị giác, hiểu ngôn ngữ và suy luận logic với ngân sách tham số tối ưu.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kỹ thuật GGCA nâng cấp tinh chỉnh tham số hiệu quả (PEFT) (chi tiết)|Kỹ thuật GGCA nâng cấp tinh chỉnh tham số hiệu quả (PEFT) — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Planeswalkers_Grassmannian_Lea|Planeswalkers: Grassmannian Learning for Parameter-Efficient Fine-Tuning]] · [link](https://arxiv.org/abs/2612.17813) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Hiện tượng Manifold Recrystallization gây suy giảm đột ngột an toàn và suy luận]]