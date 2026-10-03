---
type: concept
aliases:
- ERCF backbone
- ERCF global branch
summary: 'ERCF: backbone ResNet-18 chung lấy F1/F2/F4, channel–spatial gate và GAP
  tạo context khuôn mặt h ∈ R^512.'
tags:
- type/concept
sources:
- 2026-10-03_ERCF_Đặc_tả_phương_pháp_và_kế_hoạch_nghi
updated: '2026-10-03'
status: draft
source_count: 1
---

# ERCF — Backbone đa mức và nhánh ngữ cảnh khuôn mặt

Phần kiến trúc của [[ERCF (Eye-ROI Context Fusion)]] lo **đặc trưng**: một backbone chung cho ra feature maps nhiều mức; tầng sâu thành ngữ cảnh khuôn mặt $h$, tầng sớm cấp đặc trưng cho ROI mắt ([[ERCF — Trích xuất ROI đa mức và token mắt]]).

## 5. Backbone chung và đặc trưng nhiều mức

### 5.1. Cấu hình hiện tại

Theo draft, ERCF sử dụng backbone residual 18 lớp và lấy ba feature maps:

$$
F_1\in\mathbb{R}^{64\times56\times56},
$$

$$
F_2\in\mathbb{R}^{128\times28\times28},
$$

$$
F_4\in\mathbb{R}^{512\times7\times7}.
$$

| Feature map | Stride danh nghĩa | Vai trò trong ERCF |
|---|---:|---|
| $F_1$ | $4$ | Đặc trưng cục bộ có độ phân giải không gian cao hơn |
| $F_2$ | $8$ | Đặc trưng cục bộ với ngữ cảnh rộng hơn |
| $F_4$ | $32$ | Biểu diễn ngữ nghĩa và ngữ cảnh toàn cục |

Kích thước này phải được kiểm tra bằng một forward pass thực tế, vì thay đổi stem, stride hoặc padding sẽ làm thay đổi mapping tọa độ.

### 5.2. Vì sao lấy mắt từ hai mức?

Hai mức có sự đánh đổi:

- $F_1$ giữ nhiều vị trí không gian hơn nhưng biểu diễn còn tương đối sơ cấp.
- $F_2$ có receptive field rộng hơn nhưng ít vị trí không gian hơn.

ERCF kết hợp cả hai để tạo biểu diễn mắt vừa có cấu trúc cục bộ vừa có ngữ cảnh.

Đây là **giả thuyết thiết kế**, không phải kết luận có sẵn. Cần đối chứng giữa:

- chỉ $F_1$;
- chỉ $F_2$;
- kết hợp $F_1+F_2$.

### 5.3. Backbone chung tiết kiệm gì?

ERCF tránh chạy các encoder ảnh mắt độc lập.

Tuy nhiên, nó vẫn có chi phí bổ sung từ:

- lưu feature maps tầng sớm;
- ROI extraction;
- projection;
- [[Attention Mechanism|attention]];
- định vị mắt.

Vì vậy, hiệu quả tính toán cần đo bằng latency và bộ nhớ thực tế, không chỉ số parameters.

## 6. Nhánh biểu diễn khuôn mặt toàn cục

### 6.1. Mục tiêu

Nhánh global tạo một vector ngữ cảnh:

$$
h\in\mathbb{R}^{512}.
$$

Vector này có thể chứa nhiều loại thông tin liên quan tới ảnh khuôn mặt. Không nên mặc định nó chỉ biểu diễn head pose.

### 6.2. Channel–spatial attention gate

Theo kiến trúc hiện tại, feature map tầng sâu được tái trọng số theo hai chiều: kênh và không gian.

Một đặc tả đầy đủ cho channel gate là:

$$
a_c=
\sigma\left(
\operatorname{MLP}(\operatorname{AvgPool}_{xy}(F_4))
+
\operatorname{MLP}(\operatorname{MaxPool}_{xy}(F_4))
\right).
$$

Sau đó:

$$
F_c=a_c\odot F_4.
$$

Spatial gate:

$$
a_s=
\sigma\left(
\operatorname{Conv}_{7\times7}
\left[
\operatorname{Mean}_{c}(F_c),
\operatorname{Max}_{c}(F_c)
\right]
\right).
$$

Đầu ra:

$$
\widetilde F_4=a_s\odot F_c.
$$

Trong đó:

- $\sigma$ là sigmoid.
- $\odot$ là phép nhân theo phần tử với broadcasting.
- Hai phép pooling trong channel gate dùng chung MLP nếu triển khai theo đặc tả này.

**Cần đối chiếu code:** nếu hiện tại chỉ dùng average pooling, hãy mô tả đó là biến thể channel gate, không tự động coi là cấu hình chuẩn.

### 6.3. Global pooling

Biểu diễn khuôn mặt:

$$
h=\operatorname{GAP}(\widetilde F_4).
$$

Vai trò của gate là cho phép mô hình học tái trọng số các đặc trưng. Nó không đảm bảo loại bỏ hoàn toàn background hay đặc trưng không liên quan.

Nguồn: Đặc tả ERCF (tài liệu dán 2026-10-03), §5–6.

## Liên quan
- [[ERCF — Kiểm soát context conditioning]]
- [[ERCF — Quy trình huấn luyện và tiền xử lý]]
- [[ERCF — Thiết kế thí nghiệm và đánh giá]]
- [[ERCF — Kế hoạch cải tiến và lộ trình]]
- [[ERCF — Reliability-aware eye fusion]]
- [[ERCF — Xác định và chuẩn hoá ROI mắt]]
- [[ERCF Master Plan (Full Specification and Research Roadmap)]]
- [[ERCF — Geometry-aware ROI tokens]]