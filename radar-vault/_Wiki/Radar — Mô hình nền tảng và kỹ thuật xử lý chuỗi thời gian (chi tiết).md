---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-12
---

# Mô hình nền tảng và kỹ thuật xử lý chuỗi thời gian — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình nền tảng và kỹ thuật xử lý chuỗi thời gian]] · 6 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Chuỗi thời gian đang chứng kiến bước chuyển mình mạnh mẽ nhờ các kỹ thuật tối ưu bộ nhớ đệm, định vị lỗi và căn chỉnh [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|mô hình nền]] tảng:
- [[Radar — Mô hình nền tảng và kỹ thuật xử lý chuỗi thời gian|Rolling KV Cache]]: Khác với ngôn ngữ tự nhiên chỉ nối thêm token, suy luận streaming chuỗi thời gian đòi hỏi trượt cửa sổ (evict patch cũ, thêm patch mới). Rolling KV Cache quản lý bộ nhớ đệm theo ring buffer, cho phép giữ lại các trạng thái KV cũ và chỉ tính toán lại cho patch mới xuất hiện, giúp giảm đáng kể độ trễ mà sai số vẫn giữ dưới 1%.
- SkewGuard: Trong các hệ thống dự báo thực tế, một bước biến đổi feature bị hỏng có thể làm sai lệch kết quả mà không gây sập hệ thống. SkewGuard xếp hạng các toán tử dựa trên độ chồng lấp giữa phụ thuộc khai báo và cột tính trạng hỏng, sau đó chạy phát lại (replay) mã nguồn trên snapshot để tìm ra nguyên nhân gốc.
- SHAPE: Xử lý bài toán trôi dạt phân phối (distribution shift) bằng cách học tín hiệu ưu tiên giữa chuỗi thời gian thực tế tương lai và các phương án dịch chuyển. Khác với mô hình khuếch tán thông thường, SHAPE loại bỏ hành vi tạo ra các mode dự báo lệch lạc.
- SCALE: Đánh giá giá trị dữ liệu (Data Shapley) thường tốn kém vì phải huấn luyện lại mô hình trên số lượng tập con khổng lồ. SCALE tận dụng tính chất đa thức của hàm khai triển Taylor bậc một và bậc hai quanh các mô hình tham chiếu để tính analytical Shapley mà không cần lấy mẫu tập hợp.
- HeteroMix: Đáp ứng tính chất đa dạng của dữ liệu chuỗi thời gian đa biến (nơi một số kênh thiên về xu hướng, kênh khác thiên về chu kỳ). HeteroMix dự báo song song trên hai miền và trộn kết quả bằng gate thông minh, đạt chỉ số sai số MSE/MAE thấp nhất trên nhiều tập [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|dữ liệu giao thông]] và công nghiệp.

---

## Nguồn (6)
- [[2026-12-10_radar_SkewGuard_Lineage-Guided_Local|SkewGuard: Lineage-Guided Localization of Silent Feature Inconsistencies in Forecasting Pipelines]] · [link](https://arxiv.org/abs/2612.13786) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_SHAPE_Shift-Aware_Preference_A|SHAPE: Shift-Aware Preference Alignment for Probabilistic Time Series Forecasting]] · [link](https://arxiv.org/abs/2612.13760) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_SCALE_Size-Conditioned_Approxi|SCALE: Size-Conditioned Approximation of Data Shapley via Local Expansions]] · [link](https://arxiv.org/abs/2612.14248) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Rolling_KV_Caches_for_Efficien|Rolling KV Caches for Efficient Streaming Inference of Time-Series Foundation Models]] · [link](https://arxiv.org/abs/2612.14237) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Non-Stationary_Multi-Armed_Ban|Non-Stationary Multi-Armed Bandit Algorithms with Time Series Foundation Models]] · [link](https://arxiv.org/abs/2612.14283) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_HeteroMix_Dominance-Aware_Time|HeteroMix: Dominance-Aware Time-Frequency Fusion for Heterogeneous Multivariate Time Series Forecasting]] · [link](https://arxiv.org/abs/2612.14203) · 📅 Thu, 10 Dec 2026 00:00:00 -0500