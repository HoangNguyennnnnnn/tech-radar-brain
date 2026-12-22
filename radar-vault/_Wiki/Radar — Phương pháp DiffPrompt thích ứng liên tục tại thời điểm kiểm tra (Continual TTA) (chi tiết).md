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

# Phương pháp DiffPrompt thích ứng liên tục tại thời điểm kiểm tra (Continual TTA) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp DiffPrompt thích ứng liên tục tại thời điểm kiểm tra (Continual TTA)]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Khi triển khai mô hình AI trên các thiết bị di động/biên, môi trường xung quanh liên tục thay đổi (ngày/đêm, thời tiết nắng/mưa lặp đi lặp lại). Việc tự cập nhật trọng số mô hình lúc chạy (TTA) dễ khiến AI bị lỗi tích tụ và gây tốn pin. [[Radar — Phương pháp DiffPrompt thích ứng liên tục tại thời điểm kiểm tra (Continual TTA)|DiffPrompt]] giải quyết bằng cách đóng băng hoàn toàn mô hình AI chính. Thay vào đó, một mô hình khuếch tán siêu nhỏ sẽ quan sát dữ liệu đầu vào để "vẽ" ra một câu lệnh (prompt) tối ưu cho đúng kịch bản đó. Cách làm này giúp AI thích ứng mượt mà với môi trường thay đổi liên tục mà không lo bị hỏng bộ nhớ hay tốn tài nguyên phần cứng.

## Nguồn (1)
- [[2026-12-22_radar_Generative_Prompting_with_Diff|Generative Prompting with Diffusion for Recurring-Domain Continual Adaptation]] · [link](https://arxiv.org/abs/2612.29596) · 📅 Mon, 21 Dec 2026 00:00:00 -0500