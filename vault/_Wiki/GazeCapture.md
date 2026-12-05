---
type: concept
tags:
- type/concept
sources:
- 2026-10-03_arxiv_160605814_Eye_Tracking_for_Everyone
updated: '2026-12-06'
status: draft
source_count: 1
summary: "Tập dữ liệu theo dõi mắt trên thiết bị di động quy mô lớn với thông tin chi tiết về đối tượng, số lượng khung hình và phân chia dữ liệu."
aliases: []
---

# GazeCapture

Tập dữ liệu theo dõi mắt trên thiết bị di động quy mô lớn đầu tiên.

## Tổng quan
GazeCapture là tập dữ liệu theo dõi mắt trên thiết bị di động quy mô lớn đầu tiên. So với bộ dữ liệu lớn nhất hiện có trước đó, GazeCapture có quy mô vượt trội với số lượng người tham gia gấp khoảng 30 lần và số lượng khung hình gấp khoảng 10 lần.

## Đặc điểm và Quy mô Dữ liệu
Tập dữ liệu GazeCapture thu thập tổng cộng $2,445,504$ khung hình có thông tin cố định ánh nhìn từ 1474 đối tượng tham gia (với dữ liệu từ hơn 1450 người và gần 2.5 triệu khung hình). Chi tiết đóng góp theo thiết bị như sau:
- **iPhone**: 1249 đối tượng, đóng góp $\sim 2.1$ triệu khung hình.
- **iPad**: 225 đối tượng, đóng góp $\sim 360$ ngàn khung hình.

Về đặc tính hình học, GazeCapture có tỷ lệ các điểm ngoại lệ (outliers) về tư thế đầu $\mathbf{h}$ cao hơn đáng kể so với các tập dữ liệu MPIIGaze và [[TabletGaze]].

Trong quá trình xử lý, bộ dữ liệu ban đầu gồm $2,445,504$ khung hình được lọc lại, chọn ra $1,490,959$ khung hình thỏa mãn điều kiện có cả phát hiện khuôn mặt và mắt, tương ứng với 1471 chủ thể.

## Phân chia Tập dữ liệu
Dữ liệu của GazeCapture được chia thành ba tập: huấn luyện (training), xác thực (validation) và kiểm tra (test) với chi tiết như sau:

| Tập dữ liệu | Số lượng chủ thể | Số lượng khung hình |
| :--- | :---: | :---: |
| Huấn luyện | 1271 | $1,251,983$ |
| Xác thực | 50 | $59,480$ |
| Kiểm tra | 150 | $179,496$ |

## Đánh giá Baseline
Mô hình Baseline sử dụng SVR trên đặc trưng từ [[ImageNet Benchmark and Datasets]] kết hợp với tăng cường dữ liệu tr + te cho kết quả sai số như sau:

| Thiết bị | Sai số (Error) | Dot Error |
| :--- | :---: | :---: |
| Điện thoại di động | 2.99 cm | 2.40 cm |
| Máy tính bảng (tablet) | 5.13 cm | 4.54 cm |

## Liên quan
- [[GazeTR Training & Evaluation]]
- [[EYEDIAP]]
- [[MPIIGaze]]