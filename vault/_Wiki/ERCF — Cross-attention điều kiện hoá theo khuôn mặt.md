---
type: concept
tags:
- type/concept
sources:
- 2026-10-03_ERCF_Đặc_tả_phương_pháp_và_kế_hoạch_nghi
updated: '2026-10-03'
status: draft
source_count: 1
aliases:
- ERCF context-conditioned attention
- ERCF conditioned query
summary: 'ERCF: query q_j = LN(q_learn + W_h h) attend 240 token mắt — pooling có
  điều kiện; đối chứng query không điều kiện là thí nghiệm trọng tâm.'
---

# ERCF — Cross-attention điều kiện hoá theo khuôn mặt

Bước tổng hợp token mắt ([[ERCF — Trích xuất ROI đa mức và token mắt]]) thành một vector mỗi mắt trong [[ERCF (Eye-ROI Context Fusion)]]: query được điều kiện hoá bởi context khuôn mặt $h$ ([[ERCF — Backbone đa mức và nhánh ngữ cảnh khuôn mặt]]). Đây là thí nghiệm trọng tâm của ERCF.

## 10. Cross-attention được điều kiện hóa theo khuôn mặt

### 10.1. Cách hiểu trực quan

ROI mắt chứa nhiều vị trí đặc trưng. Thay vì lấy trung bình tất cả vị trí, ERCF học một cách tổng hợp có trọng số.

Context khuôn mặt giúp thay đổi cách tổng hợp đó giữa các ảnh.

Nói đơn giản:

> Mô hình không chỉ hỏi “trong ROI mắt có gì?”, mà còn hỏi “với ngữ cảnh khuôn mặt này, phần nào trong ROI hữu ích cho dự đoán gaze?”.

### 10.2. Tạo query

Draft chưa xác định đầy đủ phép conditioning. Một đặc tả đơn giản, phù hợp để triển khai là:

$$
q_j=
\operatorname{LN}
\left(
q_j^{\mathrm{learn}}+W_hh
\right),
$$

với:

$$
q_j^{\mathrm{learn}}\in\mathbb{R}^{128},
\qquad
W_h\in\mathbb{R}^{128\times512}.
$$

Đây là **đặc tả đề xuất**, không khẳng định code hiện tại đã dùng đúng công thức này.

Nếu conditioning đang được thực hiện bằng concatenation rồi MLP, phần Method phải mô tả phép đó thay vì công thức trên.

### 10.3. Query, key và value

Với một [[Attention Mechanism|attention]] head:

$$
Q_j=q_jW_Q,
$$

$$
K_j=U_jW_K,
$$

$$
V_j=U_jW_V.
$$

Trọng số attention:

$$
A_j=
\operatorname{softmax}
\left(
\frac{Q_jK_j^\top}{\sqrt{d_k}}
\right).
$$

Vector tổng hợp:

$$
z_j=A_jV_j.
$$

Với một query, attention thực hiện **pooling có điều kiện trên các token mắt**.

Nếu dùng nhiều head, các đầu ra được ghép và chiếu qua output projection.

### 10.4. Những thông số phải khai báo

Để tái lập, cần ghi:

- số attention heads;
- chiều key/query mỗi head;
- attention dropout;
- có hay không residual connection;
- vị trí LayerNorm;
- có hay không feed-forward block sau attention.

Không nên thêm residual hoặc feed-forward block vào bản mô tả hiện tại nếu code chưa có.

### 10.5. Vì sao cần đối chứng query không điều kiện?

Đối chứng:

$$
q_j=q_j^{\mathrm{learn}}
$$

cho biết attention pooling tự nó có lợi ích hay không.

So sánh với:

$$
q_j=q_j^{\mathrm{learn}}+W_hh
$$

cho biết context conditioning có đóng góp riêng hay không.

Đây là thí nghiệm trọng tâm của ERCF.

Nguồn: Đặc tả ERCF (tài liệu dán 2026-10-03), §10.

## Liên quan
- [[ERCF — Thiết kế thí nghiệm và đánh giá]]
- [[ERCF — Kế hoạch cải tiến và lộ trình]]
- [[ERCF — Hướng nghiên cứu tạm hoãn]]
- [[ERCF — Reliability-aware eye fusion]]
- [[ERCF — ROI jitter và huấn luyện bền vững]]
- [[ERCF — Geometry-aware ROI tokens]]
- [[ERCF — Quy trình huấn luyện và tiền xử lý]]
- [[ERCF Master Plan (Full Specification and Research Roadmap)]]
- [[ERCF — Xác định và chuẩn hoá ROI mắt]]