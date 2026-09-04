---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-09-04'
---

# Công cụ Mô phỏng Vật lý và Phân tích Kỹ thuật Tài chính — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Mô phỏng Vật lý và Phân tích Kỹ thuật Tài chính]] · 2 nguồn · 🗓 2026-08-16

## Tổng hợp đầy đủ

- **Mô phỏng vật lý cho Robot**: Newton mở rộng mô-đun `warp.sim` (đã lỗi thời) của Warp và tích hợp MuJoCo Warp làm backend chính. Động cơ này nhấn mạnh vào tính toán trên GPU, hỗ trợ định dạng OpenUSD, khả năng vi phân (differentiability) và khả năng mở rộng do người dùng định nghĩa để lặp nhanh các mô phỏng robot. Newton chạy trên Linux và Windows (yêu cầu GPU NVIDIA Maxwell trở lên, driver 545+, CUDA 12) và chạy bằng CPU trên macOS.
- **Số hóa lý thuyết giao dịch**: czsc sử dụng kiến trúc hỗn hợp Rust + Python. Phần lõi Rust (`czsc._native`) xử lý việc nhận diện phân型 (fractals), 笔 (strokes), 中枢 (pivots) và cung cấp hơn 220 hàm tín hiệu. Phần Python đóng vai trò giao diện (facade) quản lý chiến lược, kết nối nguồn dữ liệu (Tushare, CCXT, TQ) và trực quan hóa biểu đồ thông qua plotly và lightweight-charts.

## Nguồn (2)
- [[2026-08-15_radar_newton-physicsnewton|newton-physics/newton]] · [link](https://github.com/newton-physics/newton)
- [[2026-08-14_radar_wadituczsc|waditu/czsc]] · [link](https://github.com/waditu/czsc)

## Liên quan
- [[Radar — Học máy tăng cường (RL) và mô phỏng robot học]]
- [[Radar — Mô phỏng Vật lý và Lĩnh vực chuyên biệt]]