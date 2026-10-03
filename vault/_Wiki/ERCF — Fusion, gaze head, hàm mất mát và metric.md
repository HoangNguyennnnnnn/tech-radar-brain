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
- ERCF gaze head
- ERCF loss and metric
summary: 'ERCF: x = concat(z_L, z_R, h) ∈ R^768 → MLP GELU dropout 0.1 → chuẩn hoá
  FP32; cosine loss đề xuất, angular error (mean/median/P90).'
---

# ERCF — Fusion, gaze head, hàm mất mát và metric

Đầu ra của [[ERCF (Eye-ROI Context Fusion)]]: ghép hai vector mắt ([[ERCF — Cross-attention điều kiện hoá theo khuôn mặt]]) với context khuôn mặt, hồi quy vector hướng nhìn 3D, chuẩn hoá; kèm hàm mất mát đề xuất và metric đánh giá.

## 11. Fusion và hồi quy hướng nhìn

### 11.1. Ghép biểu diễn

Sau [[Attention Mechanism|attention]], có hai vector mắt:

$$
z_L,z_R\in\mathbb{R}^{128}.
$$

Ghép với biểu diễn khuôn mặt:

$$
x=
\operatorname{Concat}(z_L,z_R,h)
\in\mathbb{R}^{768}.
$$

### 11.2. Gaze head

Cấu hình hiện tại dùng MLP hai lớp, activation GELU và dropout cố định $0.1$.

Có thể mô tả:

$$
u=
W_2
\operatorname{Dropout}_{0.1}
\left(
\operatorname{GELU}(W_1x+b_1)
\right)
+b_2.
$$

Trong đó:

$$
u\in\mathbb{R}^{3}.
$$

Chiều hidden của MLP phải lấy từ code.

### 11.3. Chuẩn hóa đầu ra

Thực hiện trong FP32:

$$
\hat g=
\frac{u}
{\max(\|u\|_2,\epsilon)}.
$$

Với $\epsilon$ nhỏ để tránh chia cho zero.

Vector có norm lớn hơn $\epsilon$ sẽ được chuẩn hóa về unit vector. Nếu đầu ra gần zero, cần kiểm tra và ghi nhận thay vì mặc định phép chuẩn hóa luôn tạo một hướng hợp lệ.

## 12. Hàm mất mát và metric

Draft chưa nêu rõ loss hiện tại. Vì vậy, phần này là **đề xuất nghiên cứu**, không phải mô tả kết quả đã triển khai.

### 12.1. Loss đề xuất để khởi đầu

Một lựa chọn đơn giản là [[Cosine similarity|cosine]] loss:

$$
\mathcal L_{\mathrm{gaze}}
=
\frac1N
\sum_{i=1}^{N}
\left(
1-\hat g_i^\top g_i
\right).
$$

Giả định cả dự đoán và nhãn đã được chuẩn hóa.

Ưu điểm:

- trực tiếp tối ưu sự tương đồng hướng;
- không cần đạo hàm qua hàm $\arccos$;
- triển khai đơn giản.

Hạn chế: cosine loss không có cùng trọng số theo góc với angular loss. Khi sai số rất nhỏ, hành vi gradient khác nhau.

**Không đổi loss và kiến trúc cùng lúc trong ablation.** Trước tiên tái lập cấu hình hiện tại, sau đó mới so sánh loss.

### 12.2. Angular error để đánh giá

$$
e_i=
\frac{180}{\pi}
\arccos
\left(
\operatorname{clip}
\left(
\hat g_i^\top g_i,-1,1
\right)
\right).
$$

Ở evaluation, clipping về $[-1,1]$ xử lý sai số số học. Có thể dùng float64 cho bước tính metric.

Nên báo cáo:

- angular error trung bình;
- median;
- phân vị cao, chẳng hạn P90;
- angular error từng đối tượng.

Mean phản ánh hiệu năng tổng thể; P90 cho biết mức độ nghiêm trọng của những mẫu khó.

Nguồn: Đặc tả ERCF (tài liệu dán 2026-10-03), §11.1–11.3, §12.

## Liên quan
- [[FGI-Net (Lightweight Gaze Estimation Model)]]
- [[ERCF Master Plan (Full Specification and Research Roadmap)]]
- [[ERCF — Thiết kế thí nghiệm và đánh giá]]
- [[ERCF — Kế hoạch cải tiến và lộ trình]]
- [[ERCF — Hướng nghiên cứu tạm hoãn]]
- [[ERCF — Kiểm soát context conditioning]]
- [[ERCF — Geometry-aware ROI tokens]]
- [[ERCF — Quy trình huấn luyện và tiền xử lý]]
- [[ERCF — Xác định và chuẩn hoá ROI mắt]]
- [[ERCF — Backbone đa mức và nhánh ngữ cảnh khuôn mặt]]
- [[ERCF — Trích xuất ROI đa mức và token mắt]]