---
type: concept
aliases:
- ERCF eye bbox
- ERCF ROI localization
summary: 'ERCF: chuyển toạ độ bbox mắt theo đúng chuỗi biến đổi ảnh; chế độ A (template
  matching từ dataset) và B (landmark/detector khi triển khai).'
tags:
- type/concept
sources:
- 2026-10-03_ERCF_Đặc_tả_phương_pháp_và_kế_hoạch_nghi
updated: '2026-10-03'
status: draft
source_count: 1
---

# ERCF — Xác định và chuẩn hoá ROI mắt

Bbox hai mắt là đầu vào của [[ERCF (Eye-ROI Context Fusion)]]; trang này quy định bbox phải nằm trên ảnh nào, hai cách cung cấp bbox (khôi phục từ dataset / tạo lúc triển khai) và cách báo cáo độ chính xác định vị. Dùng bbox ở [[ERCF — Trích xuất ROI đa mức và token mắt]].

## 7. Xác định và chuẩn hóa ROI mắt

### 7.1. Bbox phải nằm trên ảnh nào?

Bounding box cần tương ứng với **ảnh thực sự được đưa vào backbone**.

Nếu bbox ban đầu được xác định trên ảnh khác, phải chuyển tọa độ qua cùng chuỗi biến đổi hình học:

1. Crop khuôn mặt.
2. Resize.
3. Padding nếu có.
4. Flip nếu có.
5. Các phép biến đổi hình học khác.

Ví dụ, với crop bắt đầu tại $(x_0,y_0)$ và resize độc lập theo hai trục:

$$
x'=s_x(x-x_0),
\qquad
y'=s_y(y-y_0).
$$

Nếu có padding, cộng thêm độ dịch tương ứng.

**Không dùng công thức resize đơn giản cho dữ liệu đã trải qua phép warp phối cảnh hoặc chuẩn hóa hình học phức tạp.** Khi đó cần sử dụng đúng phép biến đổi đã tạo ra ảnh.

### 7.2. Hai chế độ cung cấp bbox

### Chế độ A — Khôi phục ROI có hỗ trợ từ dataset

Nếu dataset cung cấp ảnh mắt crop tương ứng với ảnh nguồn, template matching có thể được dùng để tìm lại vị trí crop.

Quy trình đề xuất:

1. Xác định đúng ảnh nguồn và crop tương ứng.
2. Kiểm tra crop có bị resize, flip hoặc warp không.
3. Khớp template trong không gian ảnh phù hợp.
4. Đánh giá độ tin cậy của phép khớp.
5. Chuyển bbox sang hệ tọa độ ảnh đầu vào ERCF.
6. Lưu bbox để dùng nhất quán trong thí nghiệm.

Đây là **quy trình chuẩn bị dữ liệu**, không mặc nhiên là giải pháp định vị mắt cho ảnh mới.

### Chế độ B — ROI có thể sử dụng khi triển khai

Với ảnh mới, bbox phải được tạo bằng một phương pháp có thể chạy tại inference, chẳng hạn:

- landmark khuôn mặt;
- detector vùng mắt;
- mô hình định vị tích hợp.

Khi xây bbox từ landmarks:

1. Lấy phạm vi các điểm quanh mắt.
2. Mở rộng bbox bằng margin.
3. Kiểm tra kích thước tối thiểu.
4. Xác định cách xử lý bbox vượt biên.
5. Ghi nhận trạng thái mắt không nhìn thấy hoặc định vị thất bại.

Margin là hyperparameter cần chọn trên validation, không trên test.

### 7.3. Không dùng “định vị chính xác 100%” nếu chưa định nghĩa

Nếu báo cáo độ chính xác định vị, cần nêu rõ:

- reference bbox;
- số mẫu;
- tiêu chí thành công;
- IoU hoặc sai số tọa độ;
- tỷ lệ định vị thất bại.

Việc tìm đúng vị trí một patch không đồng nghĩa với bbox mắt đúng tuyệt đối về ngữ nghĩa.

Nguồn: Đặc tả ERCF (tài liệu dán 2026-10-03), §7.

## Liên quan
- [[ERCF — Thiết kế thí nghiệm và đánh giá]]
- [[ERCF — Geometry-aware ROI tokens]]
- [[ERCF — Backbone đa mức và nhánh ngữ cảnh khuôn mặt]]
- [[ERCF — Reliability-aware eye fusion]]
