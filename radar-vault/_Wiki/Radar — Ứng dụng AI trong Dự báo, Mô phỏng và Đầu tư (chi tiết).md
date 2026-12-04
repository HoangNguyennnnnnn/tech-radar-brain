---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-08-19
---

# Ứng dụng AI trong Dự báo, Mô phỏng và Đầu tư — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng AI trong Dự báo, Mô phỏng và Đầu tư]] · 4 nguồn · 🗓 2026-08-19

## Tổng hợp đầy đủ

- **Đầu tư định lượng tự động**: Nền tảng `Qlib` của Microsoft được trang bị `RD-Agent` (R&D-Agent-Quant), một khung đa tác nhân (multi-agent) giúp tự động hóa quy trình nghiên cứu và phát triển (R&D) trong đầu tư định lượng, bao gồm khai thác nhân tố (factor mining) từ báo cáo và tối ưu hóa mô hình chung.
- **Dự báo [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|chuỗi thời gian]]**: `TimesFM` (Time Series Foundation Model) của Google là mô hình decoder-only được huấn luyện trước cho các tác vụ dự báo. Mô hình được tích hợp trong các sản phẩm của Google như BigQuery ML, Google Sheets và Vertex Model Garden. Phiên bản mới nhất (TimesFM 2.5) hỗ trợ tinh chỉnh bằng LoRA và tích hợp các kỹ năng cho AI Agent.
- **Mô phỏng vật lý và điều khiển**: `Newton` (dự án thuộc Linux Foundation, khởi xướng bởi Disney Research, Google DeepMind và NVIDIA) mở rộng mô-đun mô phỏng của NVIDIA Warp, tích hợp MuJoCo Warp làm backend chính. Newton tập trung vào tính toán trên GPU, hỗ trợ OpenUSD và khả năng tính đạo hàm (differentiability) phục vụ huấn luyện robot. `Bonsai` mang đến giải pháp xây dựng cấu trúc cây hành vi (Behavior Trees) hiệu quả, giúp tạo ra các hệ thống AI modular và phản ứng nhanh trong game và robot.

## Nguồn (4)
- [[2026-08-18_radar_microsoftqlib|microsoft/qlib]] · [link](https://github.com/microsoft/qlib)
- [[2026-08-18_radar_Sollimannbonsai|Sollimann/bonsai]] · [link](https://github.com/Sollimann/bonsai)
- [[2026-08-17_radar_google-researchtimesfm|google-research/timesfm]] · [link](https://github.com/google-research/timesfm)
- [[2026-08-15_radar_newton-physicsnewton|newton-physics/newton]] · [link](https://github.com/newton-physics/newton)