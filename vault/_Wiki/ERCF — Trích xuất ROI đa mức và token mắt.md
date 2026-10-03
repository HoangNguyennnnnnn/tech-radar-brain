---
type: concept
aliases:
- ERCF ROI and Attention Details
- ERCF multi-level ROIAlign
- ERCF eye tokens
summary: 'ERCF: ROIAlign 12×20 trên F1 (1/4) và F2 (1/8), ghép 192 kênh, chiếu 1×1+GN
  về 128, flatten thành 240 token + positional encoding.'
tags:
- type/concept
sources:
- 2026-10-03_ERCF_Đặc_tả_phương_pháp_và_kế_hoạch_nghi
updated: '2026-10-03'
status: draft
source_count: 1
---

# ERCF — Trích xuất ROI đa mức và token mắt

Đường cục bộ của [[ERCF (Eye-ROI Context Fusion)]]: lấy ROI mắt từ hai mức đặc trưng ([[ERCF — Backbone đa mức và nhánh ngữ cảnh khuôn mặt]]) bằng ROIAlign, hợp nhất, chiếu kênh rồi biến thành chuỗi token cho [[ERCF — Cross-attention điều kiện hoá theo khuôn mặt]].

## 8. Trích xuất ROI mắt đa mức

### 8.1. ROI extraction

Với mỗi mắt $j$, ERCF trích xuất:

$$
R_j^{(1)}
=
\operatorname{ROIAlign}
\left(F_1,b_j;12,20,\frac14\right),
$$

$$
R_j^{(2)}
=
\operatorname{ROIAlign}
\left(F_2,b_j;12,20,\frac18\right).
$$

Trong ký hiệu trên:

- $(12,20)$ là kích thước đầu ra.
- $\frac14$ và $\frac18$ là spatial scale danh nghĩa.
- Bbox đầu vào đang ở hệ tọa độ ảnh $224\times224$.

Đầu ra:

$$
R_j^{(1)}\in\mathbb{R}^{64\times12\times20},
$$

$$
R_j^{(2)}\in\mathbb{R}^{128\times12\times20}.
$$

### 8.2. Ý nghĩa thực tế

ROIAlign lấy mẫu feature map tại các vị trí tương ứng với bbox và nội suy để tạo lưới kích thước cố định.

Do đó:

> Lưới $12\times20$ là số vị trí biểu diễn đầu ra, không phải bằng chứng rằng mắt có $240$ quan sát độc lập về chi tiết ảnh.

Nếu ROI nguồn rất nhỏ trên feature map, nhiều vị trí đầu ra sẽ dựa trên các điểm nguồn gần nhau.

### 8.3. Hợp nhất hai mức

Ghép theo chiều kênh:

$$
R_j=
\operatorname{Concat}_{c}
\left(R_j^{(1)},R_j^{(2)}\right).
$$

Khi đó:

$$
R_j\in\mathbb{R}^{192\times12\times20}.
$$

Chiếu về chiều đặc trưng chung:

$$
E_j=
\phi\left(
\operatorname{GN}
\left(
\operatorname{Conv}_{1\times1}(R_j)
\right)
\right).
$$

Với:

$$
E_j\in\mathbb{R}^{128\times12\times20}.
$$

Theo draft, projection và GroupNorm đã có; activation $\phi$ cần xác nhận từ code. Nếu chưa có activation, không tự thêm vào phần mô tả kiến trúc hiện tại.

### 8.4. Chia sẻ trọng số giữa hai mắt

**Đặc tả đề xuất:** dùng chung ROI projection và [[Attention Mechanism|attention]] parameters cho hai mắt, nhưng giữ embedding hoặc query riêng để phân biệt mắt trái/phải.

Lợi ích:

- hạn chế tăng parameters;
- tận dụng cấu trúc tương đồng của hai mắt;
- vẫn giữ khả năng biểu diễn bất đối xứng.

Nếu code hiện tại dùng hai module riêng, phải báo cáo đúng và đưa weight sharing vào ablation.

## 9. Biểu diễn token mắt

### 9.1. Flatten không gian

Mỗi ROI mắt được chuyển thành chuỗi token:

$$
T_j=\operatorname{Flatten}_{xy}(E_j)
\in\mathbb{R}^{240\times128}.
$$

Mỗi token tương ứng với một vị trí trên lưới ROI.

### 9.2. Positional encoding

Đặc tả cơ bản:

$$
U_j=T_j+P.
$$

Trong đó:

$$
P\in\mathbb{R}^{240\times128}.
$$

Cần ghi rõ positional encoding là:

- học được;
- cố định;
- hay xây dựng từ tọa độ hai chiều.

Không nên dùng tên chung “positional encoding” mà bỏ qua cách tạo.

**Giới hạn của cấu hình cơ bản:** positional encoding này biểu diễn vị trí trong ROI, chưa chắc biểu diễn vị trí tuyệt đối của mắt trên khuôn mặt.

Đây là một hướng cải tiến quan trọng — xem [[ERCF — Geometry-aware ROI tokens]].

Nguồn: Đặc tả ERCF (tài liệu dán 2026-10-03), §8–9.

## Liên quan
- [[ERCF Master Plan (Full Specification and Research Roadmap)]]
- [[ERCF — Thiết kế thí nghiệm và đánh giá]]
- [[ERCF — ROI jitter và huấn luyện bền vững]]
- [[ERCF — Reliability-aware eye fusion]]
- [[ERCF — Quy trình huấn luyện và tiền xử lý]]
- [[ERCF — Hướng nghiên cứu tạm hoãn]]
- [[ERCF — Kiểm soát context conditioning]]