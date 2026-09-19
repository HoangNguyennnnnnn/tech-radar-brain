---
source_count: 1
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-07-13
---

# Tận dụng GPU cũ ("E-Waste") cho phòng thí nghiệm cá nhân — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tận dụng GPU cũ (-E-Waste-) cho phòng thí nghiệm cá nhân]] · 1 nguồn · 🗓 2026-07-13

## Tổng hợp đầy đủ

Một dự án kéo dài gần một năm đã tiến hành đánh giá chi tiết hiệu năng của 15 dòng GPU doanh nghiệp [[Radar — NVIDIA thống trị phần cứng và tối ưu hóa hiệu năng AI|NVIDIA]] đã bị ngừng hỗ trợ hoặc thanh lý (thường bị coi là rác thải điện tử - "E-Waste") để xem liệu chúng có thể đáp ứng các tác vụ tính toán hiện đại hay không.

Các dòng card như Tesla K80 (24GB GDDR5), P100 (16GB) và V100 (16GB) hiện có mức giá cực kỳ rẻ trên thị trường tự do. Bằng cách thiết kế bộ tản nhiệt phù hợp, người dùng có thể lắp đặt mật độ cao các card này (ví dụ: 3 GPU và 1 card mạng 10GB vào một thùng máy ATX tiêu chuẩn).

Dự án cũng thử nghiệm việc kết hợp các GPU này với các phần cứng cũ nhưng có hiệu năng trên giá thành cực tốt như CPU Intel Xeon E5-2690 (56 luồng, giá khoảng $40) và bo mạch chủ hai socket Supermicro X10DRG-Q (7 khe PCIe, giá khoảng $200) để tạo ra một nút tính toán GPU giá rẻ cho các phòng thí nghiệm cá nhân (homelab).

---

## Nguồn (1)
- [[2026-07-13_radar_Benchmarking_15_E-Waste_GPUs_w|Benchmarking 15 "E-Waste" GPUs with Modern Workloads]] · [link](https://esologic.com/benchmarking-tesla-gpus/) · 📅 Mon, 13 Jul 2026 13:48:42 +0000