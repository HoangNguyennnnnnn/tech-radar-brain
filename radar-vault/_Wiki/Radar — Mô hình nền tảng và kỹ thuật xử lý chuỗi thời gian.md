---
aliases:
- SkewGuard
- SHAPE
- SCALE
- Rolling KV Cache
- Time Series Foundation Models
- HeteroMix
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-12'
---

# Mô hình nền tảng và kỹ thuật xử lý chuỗi thời gian

> 🔬 Nghiên cứu · 6 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- Rolling KV Cache biến đổi cơ chế lưu bộ nhớ đệm cho mô hình nền tảng chuỗi thời gian, tăng tốc độ suy luận từ 5.2 đến 6.6 lần trên TimesFM-3.0.
- SkewGuard định vị chính xác lỗi biến đổi đặc trưng ngầm (silent feature inconsistencies) trong các pipeline dự báo thông qua phân tích dòng lịch sử dữ liệu (lineage).
- SHAPE áp dụng thuật toán căn chỉnh ưu tiên (DPO) theo từng đoạn (patch-wise) để cải thiện dự báo chuỗi thời gian xác suất khi có sự dịch chuyển phân phối (distribution shift).
- SCALE xấp xỉ giá trị Data Shapley bằng khai triển địa phương theo kích thước tập hợp, giảm sai số RMSE từ 2.3 lần đến 323 lần so với phương pháp influence.
- Sử dụng [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|mô hình nền]] tảng chuỗi thời gian làm bộ dự báo cho thuật toán Bandit multi-armed phi dừng giúp đạt hiệu năng cao mà không cần tinh chỉnh tham số riêng cho từng môi trường.
- HeteroMix kết hợp dự báo song song ở miền thời gian và miền tần số thông qua cổng tự điều chỉnh trọng số dựa trên độ tự tương quan và độ hỗn loạn.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình nền tảng và kỹ thuật xử lý chuỗi thời gian (chi tiết)|Mô hình nền tảng và kỹ thuật xử lý chuỗi thời gian — chi tiết]]

## Nguồn (6)
- [[2026-12-10_radar_SkewGuard_Lineage-Guided_Local|SkewGuard: Lineage-Guided Localization of Silent Feature Inconsistencies in Forecasting Pipelines]] · [link](https://arxiv.org/abs/2612.13786) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_SHAPE_Shift-Aware_Preference_A|SHAPE: Shift-Aware Preference Alignment for Probabilistic Time Series Forecasting]] · [link](https://arxiv.org/abs/2612.13760) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_SCALE_Size-Conditioned_Approxi|SCALE: Size-Conditioned Approximation of Data Shapley via Local Expansions]] · [link](https://arxiv.org/abs/2612.14248) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Rolling_KV_Caches_for_Efficien|Rolling KV Caches for Efficient Streaming Inference of Time-Series Foundation Models]] · [link](https://arxiv.org/abs/2612.14237) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Non-Stationary_Multi-Armed_Ban|Non-Stationary Multi-Armed Bandit Algorithms with Time Series Foundation Models]] · [link](https://arxiv.org/abs/2612.14283) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_HeteroMix_Dominance-Aware_Time|HeteroMix: Dominance-Aware Time-Frequency Fusion for Heterogeneous Multivariate Time Series Forecasting]] · [link](https://arxiv.org/abs/2612.14203) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Chuỗi Thời gian & Phát hiện Bất thường]]
- [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling]]
- [[Radar — Mô hình nền tảng và Tối ưu hóa suy luận LLM (chi tiết)]]