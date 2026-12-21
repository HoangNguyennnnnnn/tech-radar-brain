---
aliases:
- ML-assisted inference
- prediction-powered inference
- PPI
- post-prediction inference
source_count: 1
sources:
- 2026-09-24_radar_Targeted_Review_for_AI-Assiste
status: draft
summary: 'Hướng dùng dự đoán của mô hình ML (nhãn không hoàn hảo) để rút kết luận
  thống kê đáng tin với ít nhãn người: PPI, post-prediction inference, ACORN'
tags:
- type/concept
type: concept
updated: '2026-12-14'
---

# Suy luận khoa học có ML trợ giúp (ML-assisted inference)

## Vấn đề chung

Ngày càng nhiều bộ dữ liệu khoa học được **AI [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|gán nhãn]]** (ảnh động vật, tiếng chim, ảnh vệ tinh, ảnh y tế, văn bản…). Mô hình ngày càng tốt nhưng sẽ không bao giờ hoàn hảo, và lỗi — đặc biệt lỗi **có hệ thống** — có thể lan vào hiểu biết khoa học. Vì thế nhà khoa học thường duyệt tay một phần lớn nhãn máy. Câu hỏi của cả hướng nghiên cứu: **làm sao rút kết luận thống kê đúng từ nhiều dự đoán máy + ít nhãn người?**

```
nhiều dự đoán ML (rẻ, có lỗi)  ─┐
                                ├─► phương pháp suy luận ─► kết luận + khoảng tin cậy đáng tin
ít nhãn người (đắt, đúng)       ─┘
```

## Các họ phương pháp

| Họ | Ý tưởng | Cách lấy nhãn người |
|---|---|---|
| Post-prediction inference | hiệu chỉnh suy luận khi biến đầu vào là dự đoán | mẫu đại diện |
| Semi-supervised / surrogate-outcome | dùng dự đoán như "kết quả thay thế" | mẫu đại diện |
| **Prediction-powered inference (PPI)** | ghép mẫu nhỏ có nhãn với nhiều dự đoán để có khoảng tin cậy hẹp hơn cho tham số quần thể ít chiều | thiết kế cố định, nhãn là mẫu hiệu chỉnh đại diện; có biến thể lấy nhãn chủ động |
| Mô hình sinh thái tích hợp điểm ML + duyệt có mục tiêu ([[ACORN (Active Continuous-Score Occupancy Modeling)]]) | đưa điểm ML vào mô hình thống kê miền ([[Mô hình chiếm cứ loài (Occupancy modeling)]]) và chọn mẫu duyệt theo [[Target EIG (Expected Information Gain hướng mục tiêu)]] | **cố ý không đại diện**, nhắm giảm bất định toàn bộ hậu nghiệm |

## Nguyên tắc rút ra

- **Tối ưu cho câu hỏi cuối, không cho bộ phân loại.** Pipeline phổ biến vẫn "lấy bộ phân loại làm trung tâm": chọn ngưỡng hay chọn mẫu để tăng độ chính xác phân loại. [[ACORN (Active Continuous-Score Occupancy Modeling)|ACORN]] cho thấy khi ngân sách duyệt hạn chế, nên phân bổ công sức chuyên gia theo đại lượng khoa học cần ước lượng.
- **Giữ thông tin điểm liên tục** thay vì ngưỡng hoá thành có/không.
- **Biết khi nào dừng**: coi dừng là bài toán ra quyết định (chi phí duyệt so với giá trị thông tin), không chỉ là chẩn đoán hội tụ.
- **Bộ phân loại kém hơn vẫn dùng được**: trong ACORN, sau khi duyệt có mục tiêu, độ đồng thuận với kết luận "đủ nhãn" cao bất kể chất lượng bộ phân loại ban đầu.

## Phạm vi áp dụng

Khuôn mẫu "AI gán nhãn hàng loạt → mô hình thống kê → kết luận" xuất hiện ở sinh thái (camera trap, âm thanh sinh học), viễn thám, [[Radar — AI trong khoa học xã hội — mô phỏng dân số, truyền thông, lịch sử|khoa học xã hội tính toán]] (phân loại văn bản), y tế (đọc ảnh), kiểm tra chất lượng công nghiệp. Cùng tinh thần, giải á quân NeurIPS 2026 về sàng lọc CV cho thấy kết luận [[Radar — Khóa Học Đánh Giá Hệ Thống AI Do Google và Kaggle Tổ Chức|đánh giá AI]] rất nhạy với lựa chọn thiết kế thí nghiệm.

## Liên quan
- [[ACORN (Active Continuous-Score Occupancy Modeling)]] · [[Mô hình chiếm cứ loài (Occupancy modeling)]] · [[Target EIG (Expected Information Gain hướng mục tiêu)]]