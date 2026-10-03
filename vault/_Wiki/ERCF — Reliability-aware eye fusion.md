---
type: concept
aliases:
- ERCF eye reliability gate
summary: 'ERCF cải tiến 3: gate r_j = σ(MLP[z_j, h, ψ(b_j), c_j]) nhân vào vector
  mắt; không phải confidence đã hiệu chỉnh.'
tags:
- type/concept
sources:
- 2026-10-03_ERCF_Đặc_tả_phương_pháp_và_kế_hoạch_nghi
updated: '2026-10-03'
status: draft
source_count: 1
---

# ERCF — Reliability-aware eye fusion

Cải tiến ưu tiên 3 của [[ERCF (Eye-ROI Context Fusion)]] (xem [[ERCF — Kế hoạch cải tiến và lộ trình]]): gate độ tin cậy cho từng mắt trước khi fusion ([[ERCF — Fusion, gaze head, hàm mất mát và metric]]).

## 18. Cải tiến ưu tiên 3 — Reliability-aware eye fusion

### 18.1. Vấn đề

Hai mắt không luôn cung cấp thông tin chất lượng như nhau:

- một mắt có thể bị che;
- bị cắt khỏi ảnh;
- bị phản chiếu kính;
- hoặc định vị không tốt.

Ghép hai vector mắt cố định yêu cầu gaze head tự xử lý mọi tình huống.

### 18.2. Giải pháp đề xuất

Học một gate cho từng mắt:

$$
r_j=
\sigma
\left(
\operatorname{MLP}_{\mathrm{rel}}
\left[
z_j,h,\psi(b_j),c_j
\right]
\right).
$$

Trong đó:

- $\psi(b_j)$ biểu diễn hình học bbox;
- $c_j$ là tín hiệu chất lượng định vị, nếu có;
- $r_j\in[0,1]$ là gate học được.

Fusion:

$$
x=
\operatorname{Concat}
\left(
r_Lz_L,r_Rz_R,h,r_L,r_R
\right).
$$

Nếu detector không cung cấp confidence, bỏ $c_j$ thay vì tạo một giá trị giả.

### 18.3. Giới hạn

Gate học từ gaze loss không tự động trở thành “xác suất mắt đáng tin”.

Không nên gọi đây là confidence đã được hiệu chỉnh nếu chưa có evaluation tương ứng.

Gate cũng có nguy cơ học bỏ qua mắt để dựa vào global feature.

### 18.4. Thí nghiệm kiểm chứng

- Không gate.
- Gate dựa trên feature.
- Gate có thêm thông tin bbox.
- Kiểm tra một mắt bị che hoặc ROI bị nhiễu.
- Kiểm tra phân bố gate để phát hiện trường hợp một nhánh bị tắt gần như hoàn toàn.

Cơ chế reliability fusion có tiền lệ liên quan: [MCGaze](https://www.alphaxiv.org/abs/2310.18131) dự đoán trọng số cho các gaze predictions từ đầu, mặt và mắt trước khi fusion. ERCF cần phân biệt rõ gate đặc trưng mắt của mình với cơ chế đó. [Confidence Fusion](https://www.alphaxiv.org/abs/2310.18131v3?page=3)

Nguồn: Đặc tả ERCF (tài liệu dán 2026-10-03), §18.

## Liên quan
- [[ERCF Master Plan (Full Specification and Research Roadmap)]]
- [[ERCF — Thiết kế thí nghiệm và đánh giá]]
- [[ERCF — Quy trình huấn luyện và tiền xử lý]]
- [[ERCF — Hướng nghiên cứu tạm hoãn]]
- [[ERCF — Kiểm soát context conditioning]]
- [[ERCF — Backbone đa mức và nhánh ngữ cảnh khuôn mặt]]
- [[ERCF — Trích xuất ROI đa mức và token mắt]]
- [[ERCF — Geometry-aware ROI tokens]]
