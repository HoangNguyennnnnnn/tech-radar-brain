---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-20
---

# Nền tảng AI mô phỏng vật lý nguồn mở NVIDIA PhysicsNeMo — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng AI mô phỏng vật lý nguồn mở NVIDIA PhysicsNeMo]] · 1 nguồn · 🗓 2026-12-20

## Tổng hợp đầy đủ

[[NVIDIA]] phát hành [[Radar — Nền tảng AI mô phỏng vật lý nguồn mở NVIDIA PhysicsNeMo|PhysicsNeMo]], một framework mã nguồn mở xây dựng trên nền PyTorch phục vụ cộng đồng nghiên cứu AI trong khoa học (AI for Science) và kỹ thuật ([[Radar — Nền tảng AI mô phỏng vật lý nguồn mở NVIDIA PhysicsNeMo|SciML]]). Nền tảng này giúp chuẩn hóa quy trình xây dựng, huấn luyện và quy mô hóa các mô hình AI mô phỏng vật lý.

PhysicsNeMo tích hợp sẵn các tài nguyên huấn luyện end-to-end cùng các module mã nguồn mở cho nhiều bài toán thực tế bao gồm:
- Khí động học: Mô hình hóa bề mặt và thể tích khí động học tổng hợp.
- Dự báo thời tiết: Công cụ StormCast hỗ trợ dự báo thời tiết vùng dạng sinh (generative).
- Đóng gói bán dẫn: Dự đoán giao diện epoxy chuyển tiếp với GeoTransolver.
- Địa vật lý & Y tế: Đảo ngược sóng toàn phần (Diffusion FWI) và dự đoán dòng chảy tim mạch với MeshGraphNet.
- Thiết kế nhiệt trung tâm dữ liệu và sản xuất bồi đắp (thiêu kết kim loại).

Framework sẵn sàng cài đặt qua gói PyTorch/CUDA, giúp tối ưu hóa hiệu năng tính toán vật lý trên hệ sinh thái phần cứng của [[NVIDIA]].

---

## Nguồn (1)
- [[2026-12-20_radar_NVIDIAphysicsnemo|NVIDIA/physicsnemo]] · [link](https://github.com/NVIDIA/physicsnemo)