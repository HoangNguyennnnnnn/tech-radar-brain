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
- ERCF Research Roadmap
- ERCF-GR
summary: 'ERCF: 3 vấn đề ưu tiên (ROI sai, mất hình học ROI, shortcut context), lộ
  trình 7 giai đoạn, cấu hình ERCF-GR (geometry + robustness).'
---

# ERCF — Kế hoạch cải tiến và lộ trình

Kế hoạch cải tiến [[ERCF (Eye-ROI Context Fusion)]]: chẩn đoán nên sửa ở đâu trước, lộ trình 7 giai đoạn kèm quy tắc dừng, và cấu hình nên thử đầu tiên. Từng cải tiến: [[ERCF — Geometry-aware ROI tokens]] · [[ERCF — ROI jitter và huấn luyện bền vững]] · [[ERCF — Reliability-aware eye fusion]] · [[ERCF — Kiểm soát context conditioning]]; hướng tạm hoãn: [[ERCF — Hướng nghiên cứu tạm hoãn]]; cách kiểm chứng: [[ERCF — Thiết kế thí nghiệm và đánh giá]].

## 15. Chẩn đoán: ERCF nên cải tiến ở đâu trước?

Ba vấn đề được chọn ưu tiên:

1. **ROI mắt có thể sai hoặc không có ở inference.**
2. **ROI được đưa về lưới chuẩn nhưng mất thông tin vị trí tuyệt đối và kích thước trên mặt.**
3. **Context có thể trở thành shortcut khiến mô hình dựa quá nhiều vào tư thế đầu.**

Những vấn đề này liên quan trực tiếp tới câu chuyện khoa học của ERCF. Giải quyết chúng có giá trị hơn việc thêm một module lớn chỉ để giảm sai số trên một split.

## 26. Kế hoạch theo giai đoạn

Thời gian dưới đây là khung công việc; thời gian chạy phụ thuộc phần cứng và số folds.

| Giai đoạn | Công việc | Sản phẩm cần có |
|---|---|---|
| 1. Audit | Kiểm tra tọa độ, bbox, gaze convention, flip, metric | Bộ sanity tests và visualization |
| 2. Tái lập | Chạy cấu hình ERCF hiện tại và global-only | Baseline ổn định, config được khóa |
| 3. Xác định cơ chế | Mean pooling, attention, conditioning, feature levels | Bảng ablation cốt lõi |
| 4. Cải tiến ít rủi ro | Geometry encoding và ROI jitter | Hai đóng góp được kiểm chứng riêng |
| 5. Robustness | Bbox triển khai, stress tests, reliability gate | Phân tích giới hạn và độ bền |
| 6. Đánh giá cuối | Protocol đầy đủ, nhiều seed cho cấu hình chính, latency | Kết quả benchmark và efficiency |
| 7. Viết paper | Method, related work, ablation, limitations | Bản thảo có thể bảo vệ được |

### Quy tắc dừng

- Nếu ROI không giúp: kiểm tra mapping tọa độ và feature quality trước khi thêm [[Attention Mechanism|attention]].
- Nếu conditioning không giúp: không cố giữ nó chỉ vì tên phương pháp.
- Nếu geometry không giúp: loại bỏ để giữ mô hình gọn.
- Nếu jitter giúp bbox nhiễu nhưng làm bbox sạch tệ hơn: trình bày trade-off, không chọn một mặt kết quả.
- Nếu gate luôn tắt mắt: kiểm tra shortcut, không diễn giải đó là “confidence tốt”.

## 27. Cấu hình cải tiến nên thử đầu tiên

Đặt tên nội bộ **ERCF-GR**, với “GR” là geometry và robustness; đây chưa phải tên một phương pháp đã được xác nhận.

### Giữ nguyên

- Backbone chung.
- ROI từ $F_1$ và $F_2$.
- Projection về $128$ chiều.
- Một query mỗi mắt.
- Gaze head hiện tại.

### Thêm theo từng bước

1. Bbox geometry embedding.
2. Token geometry embedding nếu bước đầu có ích.
3. ROI jitter.
4. Chỉ sau đó mới thử reliability gate.

### Chưa thêm

- Nhiều tầng attention.
- Encoder mắt mới.
- Backbone lớn hơn.
- Bbox refinement không supervision.
- Temporal module.

**Lý do chọn:** cấu hình này trực tiếp kiểm tra liệu ERCF có thể giữ biểu diễn hình học tốt hơn và chịu được ROI thực tế, trong khi vẫn giữ lợi thế backbone chung.

Nguồn: Đặc tả ERCF (tài liệu dán 2026-10-03), §15, §26–27.

## Liên quan
- [[ERCF Master Plan (Full Specification and Research Roadmap)]]
- [[ERCF — Backbone đa mức và nhánh ngữ cảnh khuôn mặt]]
- [[ERCF — Fusion, gaze head, hàm mất mát và metric]]
- [[ERCF — Cross-attention điều kiện hoá theo khuôn mặt]]
- [[ERCF — Quy trình huấn luyện và tiền xử lý]]
- [[ERCF — Xác định và chuẩn hoá ROI mắt]]
- [[ERCF — Trích xuất ROI đa mức và token mắt]]