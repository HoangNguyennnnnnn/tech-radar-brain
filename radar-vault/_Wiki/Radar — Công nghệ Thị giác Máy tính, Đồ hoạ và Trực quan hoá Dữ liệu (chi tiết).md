---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-11-25
---

# Công nghệ Thị giác Máy tính, Đồ hoạ và Trực quan hoá Dữ liệu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ Thị giác Máy tính, Đồ hoạ và Trực quan hoá Dữ liệu]] · 5 nguồn · 🗓 2026-11-25

## Tổng hợp đầy đủ

Các công cụ cốt lõi phục vụ việc tính toán đồ họa, [[Radar — AI đa phương tiện (Multimodal), xử lý hình ảnh, video và đồ họa 3D-4D|xử lý hình ảnh]] không gian và hiển thị dữ liệu lớn:
- **[[Thị giác Máy tính]] Vi phân (Spatial AI)**: `Kornia` cung cấp hơn 1.200 toán tử vi phân hỗ trợ hình học camera, RANSAC, phát hiện đặc trưng, phép biến đổi màu sắc... chạy trực tiếp trên GPU, tích hợp sâu vào quy trình PyTorch.
- **Trực quan hóa Dữ liệu & Luồng dữ liệu (Data Visualization)**: `deck.gl` giúp biến đổi dữ liệu JSON thành các lớp trực quan (icon, polygon, text) trên nền WebGL2/WebGPU; `Perspective` sử dụng C++ biên dịch sang WebAssembly (hỗ trợ 64-bit memory64 cho dữ liệu >4GB trong trình duyệt) để tạo các bảng dữ liệu, biểu đồ tương tác cập nhật theo thời gian thực từ Apache Arrow, CSV hoặc JSON.
- **Đo đạc 3D & Hoạt họa Web**: `ScanRuler` chạy cục bộ trong trình duyệt cho phép khớp hình học (mặt cầu, hình trụ, mặt phẳng) vào dữ liệu quét 3D để đo sai số so với bản vẽ CAD hoặc dựng lại khối STEP solid. `Motion` (tên mới của Framer Motion) kết hợp JavaScript với API trình duyệt gốc để đạt hiệu suất hoạt họa 120fps tăng tốc qua GPU.

---

## Nguồn (5)
- [[2026-11-21_radar_visgldeckgl|visgl/deck.gl]] · [link](https://github.com/visgl/deck.gl)
- [[2026-11-21_radar_perspective-devperspective|perspective-dev/perspective]] · [link](https://github.com/perspective-dev/perspective)
- [[2026-11-04_radar_CNCKitchenScanRuler|CNCKitchen/ScanRuler]] · [link](https://github.com/CNCKitchen/ScanRuler)
- [[2026-11-03_radar_korniakornia|kornia/kornia]] · [link](https://github.com/kornia/kornia)
- [[2026-11-03_radar_motiondivisionmotion|motiondivision/motion]] · [link](https://github.com/motiondivision/motion)