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

# Học liên kết một vòng (One-Shot Federated Learning) với FedLatMix — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Học liên kết một vòng (One-Shot Federated Learning) với FedLatMix]] · 1 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Học liên kết truyền thống đòi hỏi hàng trăm vòng giao tiếp giữa máy chủ và thiết bị biên, gây tốn băng thông nghiêm trọng. Học liên kết một vòng giải quyết bằng cách tổng hợp dữ liệu trong 1 lượt. [[Radar — Học liên kết một vòng (One-Shot Federated Learning) với FedLatMix|FedLatMix]] loại bỏ nhu cầu tạo [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|dữ liệu tổng hợp]] đắt đỏ, thay vào đó trộn các [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] ẩn từ các máy trạm để huấn luyện. Phương pháp cũng tích hợp các tùy chọn vi phân [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]] ([[Radar — Học Máy Liên kết & Bảo mật Quyền Riêng tư|differential privacy]]) để ngăn chặn các đợt tấn công suy đoán thành viên ([[Radar — SERSEM++- Phát hiện nhiễu loạn dữ liệu huấn luyện mã nguồn theo khối|membership inference]]).

---

## Nguồn (1)
- [[2026-12-15_radar_Mix_Once_Learn_Together_Budget|Mix Once, Learn Together: Budgeted Latent Mixing for One-Shot Federated Learning]] · [link](https://arxiv.org/abs/2612.17569) · 📅 Mon, 14 Dec 2026 00:00:00 -0500