---
type: concept
tags:
- type/concept
sources:
- 2026-10-03_arxiv_220303339_L2CS-Net_Fine-Grained_Gaze_Est
updated: '2026-12-06'
status: draft
source_count: 1
summary: "Lưu trữ số liệu thực nghiệm và kết quả đánh giá hiệu năng của mô hình L2CS-Net trên tập dữ liệu MPIIGaze và Gaze360."
aliases: []
---

# L2CS-Net — Bảng số liệu (nguồn)

Trang lưu trữ các số liệu thực nghiệm và kết quả đánh giá hiệu năng của mô hình [[L2CS-Net]].

## Hiệu năng trên tập dữ liệu MPIIGaze

Trên tập dữ liệu [[Gaze Estimation Datasets]] [[MPIIGaze]] (bao gồm MPIIFaceGaze), [[L2CS-Net]] đạt độ chính xác $3.92^{\deg}$. Khi đánh giá chi tiết theo tham số $\beta$, mô hình cho thấy kết quả lỗi góc trung bình thấp hơn mọi phương pháp SOTA khác:

| Biến thể | Lỗi góc trung bình (MPIIGaze/MPIIFaceGaze) |
| :--- | :--- |
| L2CS-Net ($\beta=1$) | $3.96^{\deg}$ |
| L2CS-Net ($\beta=2$) | $3.92^{\deg}$ |

Ngoài ra, khi so sánh với FARE-Net, [[L2CS-Net]] đạt độ chính xác gaze tốt hơn đối với 11 trên tổng số 15 đối tượng của tập dữ liệu MPIIGaze. Các kết quả này được ghi nhận trong [[Gaze Estimation Benchmark Results (MPIIGaze & Gaze360)]].

## Hiệu năng trên tập dữ liệu Gaze360

Đối với tập dữ liệu [[Gaze Estimation Datasets]] Gaze360, [[L2CS-Net]] đạt độ chính xác tổng thể là $10.41^{\deg}$. Hiệu năng của mô hình thay đổi tùy theo giá trị $\beta$ và phạm vi quan sát (Front 180° và Front Facing) như sau:

| Biến thể | Front 180° | Front Facing |
| :--- | :--- | :--- |
| L2CS-Net ($\beta=1$) | $10.41^{\deg}$ | $9.02^{\deg}$ |
| L2CS-Net ($\beta=2$) | $10.54^{\deg}$ | $9.13^{\deg}$ |

## Liên quan
- [[GazeTR — Bảng số liệu (nguồn)]]