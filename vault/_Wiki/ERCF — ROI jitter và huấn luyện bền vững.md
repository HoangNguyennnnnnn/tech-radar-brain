---
type: concept
aliases:
- ERCF bbox jitter
- ERCF robustness training
summary: 'ERCF cải tiến 2: jitter tâm (δ·w, δ·h) và scale (exp δ) của bbox khi train;
  stress test dịch 5/10/20% ROI.'
tags:
- type/concept
sources:
- 2026-10-03_ERCF_Đặc_tả_phương_pháp_và_kế_hoạch_nghi
updated: '2026-10-03'
status: draft
source_count: 1
---

# ERCF — ROI jitter và huấn luyện bền vững

Cải tiến ưu tiên 2 của [[ERCF (Eye-ROI Context Fusion)]] (xem [[ERCF — Kế hoạch cải tiến và lộ trình]]): làm nhiễu bbox có kiểm soát khi huấn luyện để chịu được bbox thực tế ([[ERCF — Xác định và chuẩn hoá ROI mắt]]).

## 17. Cải tiến ưu tiên 2 — ROI jitter và robustness training

### 17.1. Vấn đề

Nếu chỉ huấn luyện bằng bbox khôi phục rất chính xác, mô hình có thể nhạy với bbox từ landmark hoặc detector.

### 17.2. Giải pháp

Trong training, làm nhiễu bbox có kiểm soát:

$$
c_x'=c_x+\delta_xw_b,
$$

$$
c_y'=c_y+\delta_yh_b,
$$

$$
w_b'=w_b\exp(\delta_w),
\qquad
h_b'=h_b\exp(\delta_h).
$$

Các biến nhiễu được lấy mẫu quanh zero.

Không nên bắt đầu bằng nhiễu quá mạnh. Biên độ nên:

- phản ánh sai lệch bbox thực tế nếu đo được;
- hoặc được chọn trên validation theo một vài mức rõ ràng.

### 17.3. Mục tiêu

Mô hình học rằng vùng mắt không luôn được cắt hoàn hảo, nhưng vẫn phải khai thác tín hiệu hữu ích.

### 17.4. Đối chứng

- Không jitter.
- Jitter dịch tâm.
- Jitter thay đổi scale.
- Jitter kết hợp.
- Trộn bbox chuẩn với bbox từ landmark, nếu có.

### 17.5. Evaluation

Giữ nguyên checkpoint và đánh giá dưới các mức nhiễu cố định.

Ví dụ, kiểm tra dịch tâm bằng $5\%$, $10\%$, $20\%$ chiều rộng hoặc chiều cao ROI. Đây là **các mức stress test đề xuất**, không phải sai lệch đã quan sát trong dữ liệu.

**Tiêu chí giữ:** giảm mức suy giảm khi ROI sai mà không đánh đổi quá nhiều độ chính xác với bbox sạch.

Nguồn: Đặc tả ERCF (tài liệu dán 2026-10-03), §17.

## Liên quan
- [[ERCF Master Plan (Full Specification and Research Roadmap)]]
- [[ERCF — Thiết kế thí nghiệm và đánh giá]]
- [[ERCF — Trích xuất ROI đa mức và token mắt]]
- [[ERCF — Kiểm soát context conditioning]]
- [[ERCF — Hướng nghiên cứu tạm hoãn]]
- [[ERCF — Reliability-aware eye fusion]]
- [[ERCF — Geometry-aware ROI tokens]]
