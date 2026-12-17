---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-17'
status: draft
source_count: 1
---

# Chắt lọc mô hình suy luận từ Black-Box bằng MinCPSD — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Chắt lọc mô hình suy luận từ Black-Box bằng MinCPSD]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Hầu hết mô hình suy luận mạnh nhất hiện nay đều hoạt động dưới dạng API đóng, khiến việc chắt lọc (distillation) gặp khó khăn do mô hình học sinh bị ép bắt chước văn bản không do nó tự tạo ra (off-policy), dễ làm hỏng logic nội tại. MinCPSD giải quyết bằng cách không bắt học sinh chép lời giải của giáo viên. Thay vào đó, giáo viên chỉ đóng vai trò "thầy giáo chấm bài", chỉ ra điểm sai lầm nhỏ trong bài làm của học sinh. Học sinh sau đó sẽ tự suy nghĩ lại từ điểm sai đó để tìm ra đáp án đúng.

---

## Nguồn (1)
- [[2026-12-15_radar_MinCPSD_Distillation_of_a_Blac|MinCPSD: Distillation of a Black-Box Model into a Thinking Model with Minimal Contrastive On-Policy Self-Distillation]] · [link](https://arxiv.org/abs/2612.17933) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Các giải pháp bảo vệ LLM trước nguy cơ chắt lọc dữ liệu và đầu độc dữ liệu]]