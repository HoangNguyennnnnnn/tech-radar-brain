---
type: note
aliases:
- Intent-to-Transaction
- Backdoor
- Provenance Verification
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-26'
---

# Rủi ro và bảo mật trong AI

> ⚠️ Vấn đề · 2 nguồn · 🗓 🆕 Mới 2026-12-19

## Vấn đề

- **Hành vi độc hại ẩn**: Các mô hình tạo giao dịch có thể bị cài cắm [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|backdoor]] để lái giao dịch hoặc phá hoại dịch vụ mà không thể phát hiện qua kiểm tra checkpoint thông thường. · 🗓 2026-12-19
- **Vi phạm bản quyền**: Việc tinh chỉnh (fine-tuning) các mô hình nguồn mở khiến việc xác định nguồn gốc (provenance) trở nên khó khăn. · 🗓 2026-12-19

## Điểm chính

- Các phương pháp kiểm tra sự liên kết (alignment) và kiểm tra biến hình (metamorphic) có thể phát hiện hành vi phá hoại nhưng vẫn gặp khó khăn trong việc phân biệt giao dịch hợp lệ và giao dịch bị lái.
- Đề xuất phương pháp xác thực nguồn gốc bằng cách chèn trigger vào prompt mà không cần thay đổi tham số mô hình, giúp chống lại việc sao chép trái phép.

## Nguồn (2)
- [[2026-12-19_radar_Hidden_Malicious_Behaviors_in_|Hidden Malicious Behaviors in Intent-to-Transaction Agents]] · [link](https://arxiv.org/abs/2612.28362) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Provenance_Verification_for_Vi|Provenance Verification for Vision-Language Models Robust to Downstream Adaptation]] · [link](https://arxiv.org/abs/2612.28008) · 📅 Fri, 18 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — An toàn và Bảo mật mô hình AI]]
- [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo]]
- [[Radar — Rủi ro an ninh và sự cố AI]]
- [[Radar — Kiểm chứng, Bảo mật và Quản trị AI]]