---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-08-17
status: draft
source_count: 2
---

# Mô phỏng Vật lý và Lĩnh vực chuyên biệt — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô phỏng Vật lý và Lĩnh vực chuyên biệt]] · 2 nguồn · 🗓 2026-08-17

## Tổng hợp đầy đủ

- **Newton (Bài 32):** Động cơ mô phỏng vật lý mã nguồn mở được phát triển bởi Disney Research, Google DeepMind và NVIDIA. Newton chạy trên nền tảng NVIDIA Warp, tích hợp MuJoCo Warp làm backend chính. Công cụ tập trung vào tính toán trên GPU, hỗ trợ định dạng OpenUSD và khả năng tính đạo hàm (differentiability), giúp tăng tốc độ thử nghiệm trong nghiên cứu robot.
- **czsc (Bài 41):** Công cụ phân tích kỹ thuật theo lý thuyết Chan (缠中说禅) phục vụ giao dịch định lượng cổ phiếu và hợp đồng tương lai. Từ phiên bản 1.0, czsc chuyển đổi toàn bộ thuật toán nhận diện cốt lõi (phân kỳ, nét vẽ, trung khu) sang Rust, kết nối với Python qua PyO3 (`czsc._native`). Hệ thống tích hợp hơn 220 hàm tín hiệu viết bằng Rust và hỗ trợ trực quan hóa biểu đồ qua Plotly.

## Nguồn (2)
- [[2026-08-15_radar_newton-physicsnewton|newton-physics/newton]] · [link](https://github.com/newton-physics/newton)
- [[2026-08-14_radar_wadituczsc|waditu/czsc]] · [link](https://github.com/waditu/czsc)
