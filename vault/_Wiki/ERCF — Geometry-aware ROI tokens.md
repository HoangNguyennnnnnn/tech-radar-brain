---
type: concept
aliases:
- ERCF geometry embedding
summary: 'ERCF cải tiến 1: thêm toạ độ trong ROI, toạ độ chuẩn hoá trên mặt, kích
  thước bbox và danh tính mắt vào token qua MLP_geo.'
tags:
- type/concept
sources:
- 2026-10-03_ERCF_Đặc_tả_phương_pháp_và_kế_hoạch_nghi
updated: '2026-10-03'
status: draft
source_count: 1
---

# ERCF — Geometry-aware ROI tokens

Cải tiến ưu tiên 1 của [[ERCF (Eye-ROI Context Fusion)]] (xem chẩn đoán ở [[ERCF — Kế hoạch cải tiến và lộ trình]]): bổ sung thông tin hình học cho token mắt ([[ERCF — Trích xuất ROI đa mức và token mắt]]).

## 16. Cải tiến ưu tiên 1 — Geometry-aware ROI tokens

### 16.1. Vấn đề

Hai ROI có thể trông giống nhau sau khi đưa về lưới $12\times20$, dù chúng:

- nằm ở vị trí khác nhau trên khuôn mặt;
- có kích thước khác nhau;
- bị cắt hoặc che khuất khác nhau.

Positional encoding bên trong ROI chưa biểu diễn đầy đủ những khác biệt đó.

### 16.2. Giải pháp đề xuất

Với mỗi token, bổ sung thông tin vị trí:

- tọa độ tương đối trong ROI;
- tọa độ tuyệt đối chuẩn hóa trên ảnh mặt;
- kích thước ROI;
- danh tính mắt trái/phải.

Với vị trí đại diện $(\xi_t,\eta_t)$ trong ROI, tọa độ ảnh có thể biểu diễn:

$$
x_t=x_1+\xi_t(x_2-x_1),
$$

$$
y_t=y_1+\eta_t(y_2-y_1).
$$

Tọa độ chuẩn hóa:

$$
\bar x_t=\frac{x_t}{W},
\qquad
\bar y_t=\frac{y_t}{H}.
$$

Vector hình học:

$$
p_t=
\left[
\xi_t,\eta_t,
\bar x_t,\bar y_t,
\frac{w_b}{W},
\frac{h_b}{H}
\right].
$$

Token cải tiến:

$$
U_{j,t}
=
T_{j,t}
+
P_t^{\mathrm{local}}
+
\operatorname{MLP}_{\mathrm{geo}}(p_t)
+
e_j^{\mathrm{eye}}.
$$

Đây là positional representation, không phải khẳng định mỗi ROIAlign token chỉ lấy mẫu tại một điểm. Nếu ROIAlign dùng nhiều mẫu trong mỗi bin, tọa độ đại diện cần được định nghĩa nhất quán.

### 16.3. Vì sao nên thử trước?

- Chi phí nhỏ.
- Không cần encoder mới.
- Liên quan trực tiếp tới lập luận spatial correspondence.
- Có thể ablate rõ ràng.

### 16.4. Thí nghiệm

| Cấu hình | Mục đích |
|---|---|
| Không positional encoding | Kiểm tra mô hình phụ thuộc vị trí tới đâu |
| Chỉ vị trí trong ROI | Baseline vị trí cục bộ |
| Thêm bbox geometry | Kiểm tra vai trò kích thước và vị trí ROI |
| Thêm tọa độ từng token trên mặt | Kiểm tra biểu diễn hình học chi tiết |

**Tiêu chí giữ:** cải thiện trên validation subject-independent và không làm giảm độ bền khi bbox có nhiễu.

Nguồn: Đặc tả ERCF (tài liệu dán 2026-10-03), §16.

## Liên quan
- [[ERCF — Reliability-aware eye fusion]]
- [[ERCF — ROI jitter và huấn luyện bền vững]]
- [[ERCF — Hướng nghiên cứu tạm hoãn]]
- [[ERCF — Kiểm soát context conditioning]]
- [[ERCF — Xác định và chuẩn hoá ROI mắt]]
