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
- ERCF training protocol
- ERCF preprocessing
summary: 'ERCF: augmentation hình học phải biến đổi bbox+gaze cùng ảnh (flip: g_x→−g_x),
  chọn chế độ BatchNorm, mixed precision, lưu prediction từng mẫu.'
---

# ERCF — Quy trình huấn luyện và tiền xử lý

Quy tắc huấn luyện và tiền xử lý cho [[ERCF (Eye-ROI Context Fusion)]]: biến đổi ảnh–bbox–nhãn nhất quán, BatchNorm, mixed precision và thông tin bắt buộc lưu cho mỗi run.

## 13. Quy trình huấn luyện và tiền xử lý

### 13.1. Nguyên tắc bắt buộc

Ảnh, bbox và gaze label phải được biến đổi nhất quán.

#### Photometric augmentation

Thay đổi độ sáng, tương phản hoặc màu không làm thay đổi bbox và gaze label.

#### Geometric augmentation

Crop, resize, flip hoặc warp cần xử lý hình học tương ứng.

Với horizontal flip trong hệ tọa độ camera có trục ngang là $x$, phép phản xạ thường yêu cầu:

$$
(g_x,g_y,g_z)\mapsto(-g_x,g_y,g_z).
$$

Nhưng phải kiểm tra quy ước cụ thể của dataset, đồng thời cập nhật bbox và hoán đổi nhãn mắt nếu cần.

**Không áp dụng geometric augmentation theo thói quen của classification.** Đặc biệt, phép xoay ảnh không được coi là label-preserving một cách mặc định.

### 13.2. BatchNorm trong backbone

GroupNorm ở ROI projection không xử lý toàn bộ vấn đề batch nhỏ nếu backbone vẫn chứa BatchNorm.

Cần chọn và ghi rõ:

- cập nhật BatchNorm bình thường;
- cố định running statistics;
- hay thay đổi normalization.

Ưu tiên giữ backbone như hiện tại để tái lập, sau đó thực hiện một ablation riêng nếu batch nhỏ gây bất ổn.

### 13.3. Mixed precision

Có thể dùng mixed precision cho backbone và các module phù hợp.

Nên tính:

- chuẩn hóa gaze;
- dot product cho loss;
- metric góc;

trong độ chính xác phù hợp để giảm lỗi số học.

### 13.4. Thông tin phải lưu cho mỗi run

- danh sách subject train/validation/test;
- seed;
- phiên bản bbox;
- cấu hình [[Attention Mechanism|attention]];
- optimizer và learning-rate schedule;
- preprocessing;
- checkpoint selection;
- parameters và latency;
- predictions của từng mẫu.

Việc lưu prediction từng mẫu rất quan trọng: nó cho phép phân tích sai số sau này mà không phải chạy lại toàn bộ thí nghiệm.

Nguồn: Đặc tả ERCF (tài liệu dán 2026-10-03), §13.

## Liên quan
- [[ERCF — Reliability-aware eye fusion]]
- [[ERCF — Backbone đa mức và nhánh ngữ cảnh khuôn mặt]]
- [[ERCF — Thiết kế thí nghiệm và đánh giá]]
- [[ERCF — Hướng nghiên cứu tạm hoãn]]
- [[ERCF — Kiểm soát context conditioning]]
- [[ERCF — Trích xuất ROI đa mức và token mắt]]
- [[ERCF — Kế hoạch cải tiến và lộ trình]]
- [[ERCF — ROI jitter và huấn luyện bền vững]]
- [[ERCF — Cross-attention điều kiện hoá theo khuôn mặt]]
- [[ERCF — Fusion, gaze head, hàm mất mát và metric]]
- [[ERCF — Xác định và chuẩn hoá ROI mắt]]