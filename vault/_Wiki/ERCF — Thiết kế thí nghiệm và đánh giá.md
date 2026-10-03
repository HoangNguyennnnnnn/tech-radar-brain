---
type: concept
aliases:
- ERCF Experimental Design
- ERCF ablation
- ERCF evaluation protocol
summary: 'ERCF: ablation B0–B4, LOSO 15 subject với inner validation, micro/macro
  mean, đơn vị phân tích là subject, đo latency model-only và end-to-end.'
tags:
- type/concept
sources:
- 2026-10-03_ERCF_Đặc_tả_phương_pháp_và_kế_hoạch_nghi
updated: '2026-10-03'
status: draft
source_count: 1
---

# ERCF — Thiết kế thí nghiệm và đánh giá

Thiết kế thí nghiệm để kiểm chứng [[ERCF (Eye-ROI Context Fusion)]]: ablation cốt lõi, protocol leave-one-subject-out, độ ổn định, phân tích lỗi và đo hiệu quả tính toán. Lộ trình chạy các thí nghiệm này ở [[ERCF — Kế hoạch cải tiến và lộ trình]].

## 21. Bộ ablation cốt lõi

Nên đặt mã cấu hình cố định:

| Mã | Cấu hình | Câu hỏi |
|---|---|---|
| B0 | Global-only | Baseline khuôn mặt |
| B1 | Global + ROI mean pooling | ROI có hữu ích không? |
| B2 | Global + ROI attention không conditioning | Attention pooling có hữu ích không? |
| B3 | Global + ROI attention có conditioning | Context có đóng góp riêng không? |
| B4 | B3 + channel–spatial gate | Global gate có cần không? |

Sau đó, với cấu hình fusion đã chọn:

| Nhóm | Các biến thể |
|---|---|
| Feature levels | $F_1$, $F_2$, $F_1+F_2$ |
| ROI resolution | Một vài kích thước nhỏ, vừa và cấu hình hiện tại |
| Geometry | Không thêm, bbox geometry, token geometry |
| ROI robustness | Không jitter, có jitter |
| Reliability | Không gate, có gate |

**Nguyên tắc:** không thay loss, backbone, bbox source và [[Attention Mechanism|attention]] cùng lúc.

Nếu B1 gần bằng B3, đó là kết quả có giá trị: mô hình đơn giản hơn có thể là lựa chọn tốt hơn.

## 22. Protocol đánh giá subject-independent

Với bộ dữ liệu gồm $15$ đối tượng như được mô tả trong [DMAGaze](https://www.alphaxiv.org/abs/2504.11160), kế hoạch đề xuất là đánh giá leave-one-subject-out trên toàn bộ các đối tượng. [Dataset Setup](https://www.alphaxiv.org/abs/2504.11160v1?page=6)

Mỗi outer fold:

1. Giữ một người làm test.
2. Chỉ dùng những người còn lại để chọn cấu hình và checkpoint.
3. Không dùng kết quả test của outer fold để quyết định thay đổi mô hình.

Nếu cần chọn hyperparameters cho từng fold, sử dụng inner subject-level validation.

Nếu retrain trên toàn bộ outer-training subjects, số epoch hoặc stopping rule phải được xác định từ inner validation trước khi xem outer test.

**Fold 0 đã dùng để phát triển nên được xem là dữ liệu phát triển, không phải bằng chứng test độc lập cho cấu hình cuối.**

### Hai cách tổng hợp cần phân biệt

Mean theo mẫu:

$$
E_{\mathrm{micro}}
=
\frac{\sum_s n_sE_s}{\sum_s n_s}.
$$

Mean theo đối tượng:

$$
E_{\mathrm{macro}}
=
\frac1S\sum_{s=1}^{S}E_s.
$$

Trong đó:

- $E_s$ là sai số trung bình của người $s$;
- $n_s$ là số mẫu của người đó.

Dùng đúng cách tổng hợp của protocol khi so sánh với paper khác; có thể báo cáo thêm cách còn lại.

## 23. Kiểm chứng độ ổn định

Với các cấu hình quan trọng:

- chạy nhiều seed nếu ngân sách cho phép;
- so sánh trên cùng splits;
- báo cáo chênh lệch từng người;
- phân biệt biến thiên giữa seed và biến thiên giữa đối tượng.

Không bootstrap các frame như thể tất cả độc lập khi nhiều frame đến từ cùng người hoặc cùng session.

Đơn vị phân tích ưu tiên là subject.

Tiêu chí quyết định không nên chỉ là “mean giảm một chút”, mà còn gồm:

- cải thiện có nhất quán không;
- có làm một số người khó tệ hơn nhiều không;
- có còn hiệu quả khi dùng bbox triển khai được không.

## 24. Phân tích lỗi

Các nhóm nên phân tích nếu dữ liệu hoặc annotation hỗ trợ:

- head pose nhỏ/lớn;
- gaze lệch mạnh so với hướng đầu;
- ROI mắt nhỏ/lớn;
- ảnh mờ;
- kính và phản chiếu;
- một mắt không nhìn thấy;
- bbox sát biên;
- ánh sáng khó.

Mỗi nhóm báo cáo:

- số mẫu;
- mean angular error;
- P90;
- chênh lệch so với baseline.

Không gán nhãn “occlusion”, “glasses” hoặc “illumination” bằng phỏng đoán rồi trình bày như annotation chuẩn. Nếu tự chú giải một tập con, cần nêu quy trình.

## 25. Đánh giá hiệu quả tính toán

Đo hai chế độ:

### Model-only

Ảnh mặt và bbox đã có sẵn.

### End-to-end

Bao gồm bước cung cấp ROI từ ảnh đầu vào thực tế.

Báo cáo:

- tổng parameters;
- latency ở batch size $1$;
- throughput;
- peak memory;
- thiết bị;
- precision;
- kích thước ảnh;
- có warm-up và đồng bộ thiết bị khi đo hay không.

Số khoảng 11.7M trong draft chỉ nên giữ sau khi đếm toàn bộ mô hình, không chỉ backbone.

Nguồn: Đặc tả ERCF (tài liệu dán 2026-10-03), §21–25.

## Liên quan
- [[ERCF — Reliability-aware eye fusion]]
- [[ERCF — ROI jitter và huấn luyện bền vững]]
- [[ERCF — Trích xuất ROI đa mức và token mắt]]
- [[ERCF — Backbone đa mức và nhánh ngữ cảnh khuôn mặt]]
- [[ERCF Master Plan (Full Specification and Research Roadmap)]]
- [[ERCF — Xác định và chuẩn hoá ROI mắt]]