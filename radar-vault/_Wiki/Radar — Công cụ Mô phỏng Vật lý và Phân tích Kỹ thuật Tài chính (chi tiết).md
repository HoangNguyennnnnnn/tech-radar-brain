---
source_count: 2
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-09-19
---

# Công cụ Mô phỏng Vật lý và Phân tích Kỹ thuật Tài chính — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Mô phỏng Vật lý và Phân tích Kỹ thuật Tài chính]] · 2 nguồn · 🗓 2026-09-19

## Tổng hợp đầy đủ

- **[[Radar — Học máy cho khoa học và kỹ thuật — PINN, toán tử nơ-ron, mô phỏng vật lý|Mô phỏng vật lý]] cho Robot**: Newton mở rộng mô-đun `warp.sim` (đã lỗi thời) của Warp và tích hợp MuJoCo Warp làm backend chính. Động cơ này nhấn mạnh vào tính toán trên GPU, hỗ trợ định dạng OpenUSD, khả năng vi phân (differentiability) và khả năng mở rộng do người dùng định nghĩa để lặp nhanh các mô phỏng robot. Newton chạy trên Linux và Windows (yêu cầu GPU NVIDIA Maxwell trở lên, driver 545+, CUDA 12) và chạy bằng CPU trên macOS.
- **Số hóa lý thuyết giao dịch**: czsc sử dụng kiến trúc hỗn hợp Rust + Python. Phần lõi Rust (`czsc._native`) xử lý việc nhận diện phân型 (fractals), 笔 (strokes), 中枢 (pivots) và cung cấp hơn 220 hàm tín hiệu. Phần Python đóng vai trò giao diện (facade) quản lý chiến lược, kết nối nguồn dữ liệu (Tushare, CCXT, TQ) và trực quan hóa biểu đồ thông qua plotly và lightweight-charts.
- **Newton (Bài 32):** Động cơ mô phỏng vật lý mã nguồn mở được phát triển bởi Disney Research, Google DeepMind và [[NVIDIA]]. Newton chạy trên nền tảng NVIDIA Warp, tích hợp MuJoCo Warp làm backend chính. Công cụ tập trung vào tính toán trên GPU, hỗ trợ định dạng OpenUSD và khả năng tính đạo hàm (differentiability), giúp tăng tốc độ thử nghiệm trong nghiên cứu robot.
- **czsc (Bài 41):** Công cụ phân tích kỹ thuật theo lý thuyết Chan (缠中说禅) phục vụ giao dịch định lượng cổ phiếu và hợp đồng tương lai. Từ phiên bản 1.0, czsc chuyển đổi toàn bộ thuật toán nhận diện cốt lõi (phân kỳ, nét vẽ, trung khu) sang Rust, kết nối với Python qua PyO3 (`czsc._native`). Hệ thống tích hợp hơn 220 hàm tín hiệu viết bằng Rust và hỗ trợ trực quan hóa biểu đồ qua Plotly.

## Nguồn (2)
- [[2026-08-15_radar_newton-physicsnewton|newton-physics/newton]] · [link](https://github.com/newton-physics/newton)
- [[2026-08-14_radar_wadituczsc|waditu/czsc]] · [link](https://github.com/waditu/czsc)