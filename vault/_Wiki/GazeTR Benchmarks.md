---
type: concept
tags:
- type/concept
sources:
- 2026-10-03_arxiv_210514424_Gaze_Estimation_using_Transfor
updated: '2026-12-06'
status: draft
source_count: 1
summary: "Tổng hợp kết quả đánh giá hiệu năng của GazeTR và các mô hình Appearance-Based Gaze Estimation trên các tập dữ liệu chuẩn."
aliases: []
---

# GazeTR Benchmarks

Trang tổng hợp kết quả đánh giá hiệu năng của [[GazeTR]] và các mô hình [[Appearance-Based Gaze Estimation]] trên các tập dữ liệu chuẩn.

## So sánh với các mô hình Gaze Estimation

Hiệu năng của các mô hình ước lượng hướng nhìn được đánh giá thông qua sai số góc (tính bằng độ $^{\circ}$) trên các [[Gaze Estimation Datasets]] phổ biến. Bảng dưới đây chi tiết kết quả của các mô hình đối chứng:

| Mô hình | MPIIFaceGaze ($^{\circ}$) | EyeDiap ($^{\circ}$) | Gaze360 ($^{\circ}$) | RT-Gene ($^{\circ}$) |
| :--- | :---: | :---: | :---: | :---: |
| FullFace [11] | $4.93^{\circ}$ | $6.53^{\circ}$ | $14.99^{\circ}$ | $10.00^{\circ}$ |
| RT-Gene [40] | $4.66^{\circ}$ | $6.02^{\circ}$ | $12.26^{\circ}$ | $8.60^{\circ}$ |
| Dilated-Net [17] | $4.42^{\circ}$ | $6.19^{\circ}$ | $13.73^{\circ}$ | $8.38^{\circ}$ |
| Gaze360 [39] | $4.06^{\circ}$ | $5.36^{\circ}$ | $11.04^{\circ}$ | $7.06^{\circ}$ |
| CA-Net [10] | $4.27^{\circ}$ | $5.27^{\circ}$ | $11.20^{\circ}$ | $8.27^{\circ}$ |
| Mnist [15] | $6.39^{\circ}$ | $7.37^{\circ}$ | N/A | $14.9^{\circ}$ |
| GazeNet [43] | $5.76^{\circ}$ | $6.79^{\circ}$ | N/A | N/A |

Ngoài ra, mô hình AFF-Net [44] được đánh giá dựa trên hai chỉ số là POG (Point of Gaze) và Gaze Direction:
- Trên tập MPIIFaceGaze: đạt POG $4.21$ cm và Gaze Direction $3.73^{\circ}$.
- Trên tập [[EYEDIAP|EyeDiap]]: đạt POG $9.25$ cm và Gaze Direction $6.41^{\circ}$.

## Đánh giá đối chiếu với ResNet-50

Khi so sánh với kiến trúc ResNet-50, mô hình này có số lượng tham số (Params) là $25.5$ M, con số này gấp đôi số tham số của [[GazeTR-Conv]]. Kết quả thực nghiệm của ResNet-50 trên các tập dữ liệu như sau:
- MPIIFaceGaze: $4.11^{\circ}$
- EyeDiap: $5.27^{\circ}$
- Gaze360: $10.73^{\circ}$
- RT-Gene: $6.54^{\circ}$

## Liên quan
- [[Gaze Estimation Benchmark Results (MPIIGaze & Gaze360)]]
- [[iTracker]]
- [[TabletGaze]]
- [[GazeTR — Bảng số liệu (nguồn)]]
- [[GazeTR Training & Evaluation]]