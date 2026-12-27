---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- FedLatMix
- One-Shot Federated Learning
- Latent Mixing
- Knowledge Distillation
- Data Privacy
updated: '2026-12-27'
status: draft
source_count: 1
---

# Học liên kết một vòng (One-Shot Federated Learning) với FedLatMix

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- FedLatMix là khung học liên kết một vòng không cần bộ tạo sinh (generator-free), giúp tổng hợp thông tin từ các máy trạm chỉ trong 1 lần truyền duy nhất.
- Máy trạm gửi các điểm trung bình đặc trưng ẩn (sampled feature midpoints) cùng với tham số phân loại về máy chủ.
- Máy chủ dùng cơ chế chắt lọc tri thức theo trọng số độ tin cậy (confidence-weighted distillation) để huấn luyện mô hình toàn cục mà không cần dữ liệu proxy công khai.
- Đạt độ chính xác cao nhất ở 48/54 kịch bản thử nghiệm; trên CIFAR-100 với dữ liệu không đồng nhất nghiêm trọng, FedLatMix đạt 67.17% (vượt 10.59% so với baseline).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Học liên kết một vòng (One-Shot Federated Learning) với FedLatMix (chi tiết)|Học liên kết một vòng (One-Shot Federated Learning) với FedLatMix — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_Mix_Once_Learn_Together_Budget|Mix Once, Learn Together: Budgeted Latent Mixing for One-Shot Federated Learning]] · [link](https://arxiv.org/abs/2612.17569) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Latent-R1- Suy luận hỗn hợp hiệu quả với mã ẩn rời rạc]]
- [[Radar — Học Máy Liên kết & Bảo mật Quyền Riêng tư (chi tiết)]]
- [[Radar — Học Máy Liên kết & Bảo mật Quyền Riêng tư]]
- [[Radar — Hệ thống luồng dữ liệu Millrace huấn luyện mô hình dự đoán (Draft Model)]]