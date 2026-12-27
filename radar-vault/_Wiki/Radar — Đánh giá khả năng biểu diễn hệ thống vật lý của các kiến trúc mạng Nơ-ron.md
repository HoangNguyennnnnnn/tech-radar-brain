---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Physics Representation
- Thermal Behavior
- CNN vs MLP
- Spectral Filters
- Diffusion Kernel
- Joule Law
updated: '2026-12-27'
status: draft
source_count: 1
---

# Đánh giá khả năng biểu diễn hệ thống vật lý của các kiến trúc mạng Nơ-ron

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- Khảo sát khả năng biểu diễn hệ thống vật lý thực tế (dẫn nhiệt 3D trên chip bán dẫn) của các kiến trúc MLP, CNN, LSTM, Transformer và FNO.
- Sai số dự báo chênh lệch tới 2 cấp độ (2 orders of magnitude) hoàn toàn do cấu trúc mô hình quyết định chứ không phải do kích thước tham số.
- Mạng CNN chỉ với 609 trọng số dự đoán trường nhiệt độ chính xác gấp 60 lần mô hình MLP dày đặc có 394.368 trọng số.
- Mô hình khôi phục đúng các đặc tính vật lý nội tại (như mô-men của nhân khuếch tán, trạng thái ô LSTM đóng vai trò như dung dung lượng nhiệt).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Đánh giá khả năng biểu diễn hệ thống vật lý của các kiến trúc mạng Nơ-ron (chi tiết)|Đánh giá khả năng biểu diễn hệ thống vật lý của các kiến trúc mạng Nơ-ron — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Neural_Networks_for_the_Repres|Neural Networks for the Representation of Physical Systems: What Do They Learn?]] · [link](https://arxiv.org/abs/2612.17617) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Nén toán tử mạng Neural bằng QTT cho mô phỏng Từ thủy động lực 3D]]
- [[Radar — Học máy cho khoa học và kỹ thuật — PINN, toán tử nơ-ron, mô phỏng vật lý]]