---
type: concept
aliases:
- ERCF gated conditioning
- ERCF head-pose shortcut
summary: 'ERCF cải tiến 4: q_j = LN(q_learn + α_j(h)⊙W_h h) với gate α học được; head-pose
  auxiliary loss chỉ thử khi có nhãn pose.'
tags:
- type/concept
sources:
- 2026-10-03_ERCF_Đặc_tả_phương_pháp_và_kế_hoạch_nghi
updated: '2026-10-03'
status: draft
source_count: 1
---

# ERCF — Kiểm soát context conditioning

Cải tiến ưu tiên 4 của [[ERCF (Eye-ROI Context Fusion)]] (xem [[ERCF — Kế hoạch cải tiến và lộ trình]]): kiểm soát mức ảnh hưởng của context khuôn mặt lên query ([[ERCF — Cross-attention điều kiện hoá theo khuôn mặt]]) để tránh shortcut theo tư thế đầu.

## 19. Cải tiến ưu tiên 4 — Kiểm soát context conditioning

### 19.1. Vấn đề shortcut

Context là cần thiết, nhưng quá nhiều context có thể khiến mô hình suy gaze từ tư thế đầu thay vì đọc mắt.

Một giới hạn tương tự được ghi nhận trong [MCGaze](https://www.alphaxiv.org/abs/2310.18131): các trường hợp hướng mắt và hướng đầu xung đột mạnh là một nhóm failure case. [Failure Cases](https://www.alphaxiv.org/abs/2310.18131v3?page=4)

### 19.2. Cải tiến đơn giản: gated conditioning

Thay vì luôn cộng toàn bộ context:

$$
q_j=
\operatorname{LN}
\left(
q_j^{\mathrm{learn}}
+
\alpha_j(h)\odot W_hh
\right).
$$

Gate có thể là scalar hoặc vector:

$$
\alpha_j(h)=\sigma(\operatorname{MLP}_{\alpha}(h)).
$$

Mục tiêu: cho phép mô hình điều chỉnh mức độ ảnh hưởng của context.

### 19.3. Phân tích quan trọng hơn module mới

Cần kiểm tra:

- cùng khoảng head pose nhưng gaze khác nhau;
- head pose và gaze lệch nhau lớn;
- ROI mắt bị thay đổi trong khi global context giữ nguyên.

Việc tráo context giữa hai mẫu có thể dùng làm diagnostic, nhưng tạo cặp feature không tự nhiên. Nó không phải bằng chứng nhân quả hoàn chỉnh.

### 19.4. Head-pose auxiliary supervision

Chỉ nên thử khi có nhãn pose phù hợp.

Có thể thêm một head phụ:

$$
\hat p=f_{\mathrm{pose}}(h).
$$

Loss tổng:

$$
\mathcal L
=
\mathcal L_{\mathrm{gaze}}
+
\lambda_{\mathrm{pose}}\mathcal L_{\mathrm{pose}}.
$$

Tuy nhiên, đây không phải ưu tiên đầu tiên: pose supervision có thể giúp tổ chức context, nhưng cũng có thể tăng shortcut nếu fusion không được kiểm soát.

Nguồn: Đặc tả ERCF (tài liệu dán 2026-10-03), §19.

## Liên quan
- [[ERCF — Backbone đa mức và nhánh ngữ cảnh khuôn mặt]]
- [[ERCF — Hướng nghiên cứu tạm hoãn]]
- [[ERCF — ROI jitter và huấn luyện bền vững]]
- [[ERCF — Reliability-aware eye fusion]]
