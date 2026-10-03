---
type: concept
aliases:
- ERCF future work
summary: 'ERCF tạm hoãn: multi-query pooling, tương tác hai mắt, bbox refinement có
  học, tăng độ phân giải ảnh, mở rộng video.'
tags:
- type/concept
sources:
- 2026-10-03_ERCF_Đặc_tả_phương_pháp_và_kế_hoạch_nghi
updated: '2026-10-03'
status: draft
source_count: 1
---

# ERCF — Hướng nghiên cứu tạm hoãn

Các hướng nghiên cứu của [[ERCF (Eye-ROI Context Fusion)]] đã cân nhắc nhưng **chưa nên làm ngay** — sau khi các cải tiến ưu tiên ([[ERCF — Kế hoạch cải tiến và lộ trình]]) được kiểm chứng.

## 20. Các hướng nghiên cứu tiếp theo, nhưng chưa nên làm ngay

### 20.1. Multi-query pooling

Thay một query bằng một vài query cho mỗi mắt.

Mục tiêu: tạo nhiều vector tổng hợp, thay vì ép toàn bộ ROI vào một vector duy nhất.

Nhưng nhiều query có thể học cùng một kiểu [[Attention Mechanism|attention]]. Chỉ giữ nếu có lợi ích thực nghiệm rõ.

### 20.2. Tương tác giữa hai mắt

Sau khi có $z_L$, $z_R$ và một context token, dùng một attention block nhỏ trên ba token.

Ưu điểm: tạo tương tác trực tiếp giữa hai mắt với chi phí thấp.

Đối chứng bắt buộc: MLP fusion có số parameters gần tương đương.

### 20.3. Điều chỉnh bbox có học

Dự đoán correction nhỏ từ bbox ban đầu:

$$
\Delta b_j=f_{\mathrm{refine}}(h,z_j).
$$

Đây là hướng rủi ro hơn vì:

- ROI có thể trôi sang vùng không phải mắt;
- gaze loss không đủ để bảo đảm bbox đúng;
- gradient theo tọa độ phụ thuộc implementation của ROI sampling.

Nếu nghiên cứu hướng này, nên có supervision định vị hoặc ràng buộc correction; phải kiểm tra khả năng truyền gradient của toán tử thực tế.

### 20.4. Tăng thông tin ảnh đầu vào

Nếu ROI mắt trên ảnh mặt quá nhỏ, không có positional encoding hay attention nào khôi phục được thông tin ảnh đã mất.

Một thí nghiệm chẩn đoán là tăng độ phân giải ảnh mặt và so sánh với baseline global-only ở cùng độ phân giải.

Hướng này có thể tăng chi phí mạnh, nên cần đo latency và memory.

### 20.5. Temporal extension

Chỉ nên mở rộng sang video sau khi phiên bản ảnh đơn được xác lập.

Đây là một bài toán nghiên cứu khác, có rủi ro làm mờ đóng góp hiện tại.

**Chưa ưu tiên backbone lớn, module ngôn ngữ hoặc cơ chế chuyên gia.** Chúng làm tăng số biến thí nghiệm trước khi nguyên nhân cải thiện của ERCF được xác định.

Nguồn: Đặc tả ERCF (tài liệu dán 2026-10-03), §20.

## Liên quan
- [[ERCF Master Plan (Full Specification and Research Roadmap)]]
- [[ERCF — Reliability-aware eye fusion]]