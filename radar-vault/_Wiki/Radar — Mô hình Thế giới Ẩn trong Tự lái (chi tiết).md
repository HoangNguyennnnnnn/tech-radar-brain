---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2027-01-01
status: draft
source_count: 1
---

# Mô hình Thế giới Ẩn trong Tự lái — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Thế giới Ẩn trong Tự lái]] · 1 nguồn · 🗓 2027-01-01

## Tổng hợp đầy đủ

LaGym giải quyết hạn chế của các mô hình thế giới trước đây trong xe tự lái — vốn chỉ dùng dự đoán để lập kế hoạch tĩnh chứ không tương tác vòng lặp kín để luyện policy. Hệ thống sử dụng bộ dữ liệu LaGym-Data được lấy mẫu quỹ đạo trong các cảnh quay thực tế được dựng lại. Bằng cách thực hiện các chuỗi cuộn ẩn (latent rollouts) thay vì sinh ra hình ảnh hoàn chỉnh, LaGym triển khai hiệu quả thuật toán Học tăng cường dựa trên mô hình (Model-based RL) và Tối ưu hóa tại thời điểm kiểm thử (Test-time optimization - TTO). Hệ thống đạt điểm an toàn 68.98 trên NavSafe-$\infty$ và 90.9 PDMS trên NAVSIM v1 mà không cần tương tác thêm với bộ mô phỏng bên ngoài.

---

## Nguồn (1)
- [[2027-01-01_radar_LaGym_Optimizing_Autonomous_Dr|LaGym: Optimizing Autonomous Driving through Closed-Loop Interaction with Latent World Models]] · [link](https://arxiv.org/abs/2612.48061) · 📅 Thu, 31 Dec 2026 00:00:00 -0500
