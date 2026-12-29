---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-29
status: draft
source_count: 5
---

# Thuật toán Dự báo Xác suất và Phát hiện Bất thường Chuỗi Thời gian — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thuật toán Dự báo Xác suất và Phát hiện Bất thường Chuỗi Thời gian]] · 5 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Các thuật toán mới xử lý hiệu quả dữ liệu chuỗi thời gian, cảm biến và tối ưu hóa hệ thống. FATES sử dụng 3 chỉ số nhân chứng (witnesses) kết hợp ở 4 tỷ lệ để phát hiện bất thường dữ liệu đa biến mà không cần pretrain hay tối ưu từng chuỗi. Thuật toán chưng cất mô hình outlier tabular biến mô hình lớn thành mạch logic nhỏ gọn (trung vị 3.2 KiB), giảm độ trễ CPU tối đa hàng nghìn lần trên lô 1,024 dòng. ATF cải thiện mô hình khuếch tán điều kiện bằng cách thêm trường biến đổi thích ứng theo đầu vào, bắt được các tương tác bậc cao trong dự báo thời tiết và giao thông. Trong lĩnh vực cảm biến, GLSense giải quyết hiện tượng quên thảm họa (catastrophic forgetting) của nhận dạng WiFi khi môi trường thay đổi. Đối với vận hành năng lượng/kho bãi, MSNNP sử dụng mạng thần kinh xấp xỉ hàm cost-to-go, nhúng trực tiếp vào bài toán tối ưu toán học với sai số được khống chế bởi chuỗi residual Bellman.

## Nguồn (5)
- [[2026-12-15_radar_Distilling_Tabular_Outlier_Fou|Distilling Tabular Outlier Foundation Models into Efficient Logic Circuits]] · [link](https://arxiv.org/abs/2612.17774) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_A_Conditional_Diffusion-based_|A Conditional Diffusion-based Model with Adaptive Transformation Fields for Probabilistic Forecasting]] · [link](https://arxiv.org/abs/2612.17974) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_GLSense_Continual_WiFi_Sensing|GLSense: Continual WiFi Sensing under Activity and Domain Changes]] · [link](https://arxiv.org/abs/2612.17504) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_FATES_Training-Free_Multi-Scal|FATES: Training-Free Multi-Scale Evidence Aggregation for Time-Series Anomaly Detection]] · [link](https://arxiv.org/abs/2612.18093) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_A_Neural_Network-based_Framewo|A Neural Network-based Framework for Non-convex Multistage Stochastic Optimization]] · [link](https://arxiv.org/abs/2612.17666) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
