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

# Phương pháp RoLT điều khiển robot bằng văn bản không cần kiến trúc VLA chuyên — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp RoLT điều khiển robot bằng văn bản không cần kiến trúc VLA chuyên]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Trái với quan niệm phổ biến rằng điều khiển robot cần các mô hình Thị giác-Hành động (VLA) thiết kế riêng, phương pháp [[Radar — Phương pháp RoLT điều khiển robot bằng văn bản không cần kiến trúc VLA chuyên|RoLT]] chứng minh một mô hình VLM tiêu chuẩn chỉ cần xuất đầu ra dạng văn bản vẫn đánh bại các VLA hiện đại nhất. Bằng cách đơn giản hóa dữ liệu chuỗi hành động (nén các điểm di chuyển thừa bằng thuật toán RDP) và cho AI xem hình ảnh ở 2 thời điểm liên tiếp, RoLT giúp robot xử lý mượt mà các tác vụ phức tạp với tần số điều khiển cao (15-20Hz) mà không bị khựng.

---

## Nguồn (1)
- [[2026-12-22_radar_RoLT_Robot_Learning_with_Text|RoLT: Robot Learning with Text]] · [link](https://arxiv.org/abs/2612.30082) · 📅 Mon, 21 Dec 2026 00:00:00 -0500