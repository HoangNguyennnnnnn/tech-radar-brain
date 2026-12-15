---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-15
---

# Khung tinh chỉnh liên kết SplitFT cho thiết bị biên không đồng nhất — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung tinh chỉnh liên kết SplitFT cho thiết bị biên không đồng nhất]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Việc tinh chỉnh LLM trên thiết bị biên thường bị ngắt đoạn do thiết bị phải chờ máy chủ tính toán gradient rồi gửi lại để thiết bị thực hiện lan truyền ngược. [[Radar — Khung tinh chỉnh liên kết SplitFT cho thiết bị biên không đồng nhất|SplitFT]] chuyển toàn bộ tải tính toán lan truyền ngược về phía máy chủ, giải phóng thiết bị biên để chỉ tập trung cho việc tính toán lan truyền tiến (forward). Đồng thời, cơ chế feature patching giúp xử lý tình trạng lệch phân phối đặc trưng do tốc độ phần cứng và dữ liệu giữa các thiết bị không đồng đều.

---

## Nguồn (1)
- [[2026-12-15_radar_SplitFT_Device-Server_Pipeline|SplitFT: Device-Server Pipeline Parallelism for Heterogeneity-Aware Split Federated Fine-Tuning]] · [link](https://arxiv.org/abs/2612.17989) · 📅 Mon, 14 Dec 2026 00:00:00 -0500