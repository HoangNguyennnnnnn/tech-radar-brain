---
type: entity
tags:
- type/note
sources:
- 2026-10-03_arxiv_150402863_Appearance-Based_Gaze_Estimati
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- MPII Gaze
- MPIIGaze Dataset
summary: 'Dataset gaze in-the-wild của MPII: 213,659 ảnh từ 15 người dùng laptop hằng
  ngày; đánh giá leave-one-person-out.'
---

# MPIIGaze

## Tổng quan

MPIIGaze (hay **MPIIGaze dataset**) là một **large-scale benchmark dataset** cho bài toán [[Appearance-Based Gaze Estimation|appearance-based gaze estimation]], được phát triển bởi nhóm nghiên cứu tại **Max Planck Institute for Informatics (MPII)**. Đây là tập dữ liệu gaze in-the-wild được xây dựng thông qua quá trình thu thập dữ liệu dài hạn, cung cấp các biến thể về diện mạo mắt lớn hơn đáng kể so với các tập dữ liệu như [[Eyediap]] hay UT Multiview, đặc biệt là đối với những người dùng đeo kính.

## Thông tin chính

| Field | Value |
|---|---|
| **Tác giả** | Xucong Zhang, Yusuke Sugano, Mario Fritz, Andreas Bulling |
| **Năm** | 2015 |
| **Số lượng ảnh** | 213,659 |
| **Số người** | 15 participants |
| **Điều kiện** | In-the-wild (tự nhiên, sử dụng laptop hàng ngày) |
| **Ground truth** | 2D gaze position trên màn hình + 3D gaze direction |

## Đặc điểm

- Thu thập trong **điều kiện tự nhiên** khi người dùng sử dụng laptop hàng ngày.
- **Quy trình thu thập**: Phần mềm thu thập chạy như một dịch vụ nền trên laptop. Cứ mỗi 10 phút, hệ thống tự động yêu cầu người tham gia nhìn vào một chuỗi ngẫu nhiên gồm 20 vị trí trên màn hình.
- **Xử lý tọa độ**: Vị trí ánh nhìn trên màn hình được chuyển đổi thành các vị trí 3D vật lý trong hệ tọa độ camera bằng cách sử dụng các tham số nội tại của camera và phương pháp hiệu chuẩn dựa trên gương.
- Đa dạng về: ánh sáng, head pose, biểu cảm khuôn mặt, kính mắt.
- Quy mô chi tiết: Tổng cộng 213.659 hình ảnh từ 15 người tham gia, số lượng hình ảnh mỗi người dao động từ 1.498 đến 34.745 hình.
- Cung cấp cả **eye images** và **full face images** đã được normalize.
- Evaluation protocol chuẩn: **leave-one-person-out cross-validation**.
- Metric: **Mean Angular Error** (độ).

## Chú thích và Nhãn (Annotations)

Một tập con ngẫu nhiên gồm 10.848 hình ảnh đã được các chuyên gia con người chú thích chi tiết:
- **Điểm mốc khuôn mặt**: Bao gồm 12 điểm mốc theo phong cách LFW mở rộng.
- **Chi tiết chú thích**: Bao gồm hộp bao quanh khuôn mặt (face bounding box), hai hộp bao quanh mắt và vị trí chính xác của đồng tử trái và phải.

## Ý nghĩa

- Là **benchmark chuẩn** được sử dụng rộng rãi nhất trong nghiên cứu gaze estimation.
- Thúc đẩy phát triển các phương pháp person-independent gaze estimation.
- Đại diện cho thách thức thực tế của bài toán gaze estimation in-the-wild.
- **Vai trò trong huấn luyện**: Do có độ biến động ngoại quan cao, các mô hình được huấn luyện trên MPIIGaze thể hiện khả năng thích nghi tốt hơn với các điều kiện ánh sáng khác nhau so với các mô hình pre-trained trên UT Multiview, khẳng định tầm quan trọng của sự đa dạng diện mạo trong dữ liệu huấn luyện đối với độ bền vững của hệ thống.

## Liên kết

- **Sử dụng trong:** [[Full-Face Gaze Estimation (Spatial Weights CNN)]]
- **Related:** [[EYEDIAP]], Appearance-Based Gaze Estimation

## Tham khảo

```bibtex
@inproceedings{zhang2015appearance,
  title={Appearance-based gaze estimation in the wild},
  author={Zhang, Xucong and Sugano, Yusuke and Fritz, Mario and Bulling, Andreas},
  booktitle={Proceedings of the IEEE CVPR},
  pages={4511--4520},
  year={2015}
}
```

## Liên quan
- [[Gaze Estimation Benchmark Results (MPIIGaze & Gaze360)]]
- [[Gaze Estimation Datasets]]
- [[TabletGaze]]
- [[GazeCapture]]
- [[Appearance-Based Gaze Estimation — Bảng số liệu (nguồn)]]