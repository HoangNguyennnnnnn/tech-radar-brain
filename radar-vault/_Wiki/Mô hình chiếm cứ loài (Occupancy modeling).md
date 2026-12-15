---
aliases:
- Occupancy model
- Occupancy modeling
- mô hình chiếm cứ
- continuous-score occupancy model
source_count: 1
sources:
- 2026-09-24_radar_Targeted_Review_for_AI-Assiste
status: draft
summary: Mô hình thống kê sinh thái tách "loài có mặt ở điểm" khỏi "có bị phát hiện
  không"; nền của ACORN và giám sát đa dạng sinh học bằng AI
tags:
- type/concept
type: concept
updated: '2026-12-14'
---

# Mô hình chiếm cứ loài (Occupancy modeling)

## Là gì

Occupancy model là mô hình biến ẩn phân cấp (hierarchical latent variable model) dùng trong sinh thái để trả lời: **một loài có sống ở điểm khảo sát này không?** Điểm mấu chốt: nó **tách hai xác suất** mà dữ liệu thô trộn lẫn:

```
              loài CÓ MẶT ở điểm i ?   ── ψ_i  (occupancy, phụ thuộc môi trường: rừng, độ cao…)
                       │ có
                       ▼
   lần khảo sát j (1 ngày camera / 1 bản ghi) PHÁT HIỆN được không? ── p_ij (detection: thời tiết, thiết bị…)
```

"Không thấy" chưa chắc là "không có" — con vật có thể ở đó nhưng đi vắng, trốn, hoặc tiếng kêu bị gió át. Nhờ khảo sát lặp lại nhiều lần ở cùng một điểm (gọi là *replicate*), mô hình ước lượng được cả ψ lẫn p, nên suy luận không bị lệch do phát hiện không hoàn hảo. Cả hai xác suất đều có thể phụ thuộc vào biến môi trường (*covariate*) qua hàm logistic.

## Vì sao quan trọng

- Được hướng dẫn Sách Đỏ IUCN công nhận là công cụ phù hợp để phân tích định lượng nguy cơ tuyệt chủng.
- Dùng để giám sát loài xâm lấn, xác định khu ưu tiên bảo tồn, hỗ trợ quản lý bảo tồn.
- Kết quả cho ra (a) bản đồ/thứ hạng điểm theo khả năng có loài, (b) kết luận "yếu tố môi trường X làm tăng/giảm khả năng loài xuất hiện".

## Khi dữ liệu do AI gán nhãn

Mô hình chiếm cứ cổ điển chỉ xử lý **âm tính giả** (có mà không thấy). Nhãn từ bộ phân loại ML còn thêm **dương tính giả** (không có mà báo có). Bỏ qua lỗi này có thể làm lệch suy luận đáng kể, dù một số nghiên cứu thấy suy luận khá bền với lỗi phân loại trong vài bối cảnh. Có ba cách đưa điểm ML vào:

| Cách | Làm gì | Nhược điểm |
|---|---|---|
| Ngưỡng hoá (thresholding) | điểm > ngưỡng → coi là phát hiện | mất thông tin, chọn ngưỡng tuỳ ý |
| Mô hình điểm liên tục "joint" (Rhinehart et al.) | mô hình phân phối điểm ML theo trạng thái phát hiện ẩn, ước lượng chung với tham số sinh thái | khi mô hình điểm sai đặc tả có thể tạo vòng phản hồi |
| Mô hình "decoupled" của [[ACORN (Active Continuous-Score Occupancy Modeling)]] | hiệu chuẩn điểm chỉ từ điểm + nhãn đã duyệt; thông tin chảy một chiều sang mô hình chiếm cứ | vẫn giả định phân phối điểm dạng Normal theo lớp |

Trong [[ACORN (Active Continuous-Score Occupancy Modeling)|ACORN]], điểm phân loại được đổi sang log Bayes factor rồi cộng vào log-odds phát hiện của replicate chưa duyệt. Riêng việc đưa điểm ML vào (chưa duyệt mẫu nào) đã nâng độ đồng thuận với kết luận "đủ nhãn" từ 0,434 lên 0,693 trên dữ liệu âm thanh.

## Giới hạn thường gặp

- Giả định trạng thái chiếm cứ **không đổi** trong suốt mùa khảo sát (single-season).
- Mô hình một loài bỏ qua tương tác giữa loài; loài rất hiếm khó ước lượng ngay cả khi đủ nhãn.
- Cần nhiều lần khảo sát lặp ở mỗi điểm.

## Liên quan
- [[ACORN (Active Continuous-Score Occupancy Modeling)]] · [[Target EIG (Expected Information Gain hướng mục tiêu)]] · [[Suy luận khoa học có ML trợ giúp (ML-assisted inference)]]