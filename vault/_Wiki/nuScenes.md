---
type: concept
tags:
- type/concept
sources:
- 2026-10-04_arxiv_260903602_SV-WAM_An_Efficient_Surround-V
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["nuScenes dataset"]
summary: "nuScenes là bộ dữ liệu chuẩn quy mô lớn đánh giá các hệ thống lái xe tự hành, mô hình thế giới và dự báo quỹ đạo đa camera."
---

# nuScenes

Bộ dữ liệu chuẩn đánh giá các mô hình lái xe tự hành và dự báo quỹ đạo đa camera toàn cảnh (surround-view).

## Giới thiệu chung về nuScenes và Đánh giá Hiệu năng

nuScenes là tập dữ liệu quy mô lớn thường được sử dụng để đánh giá các hệ thống [[SV-WAM]], mô hình thế giới (world model) và các phương pháp quy hoạch quỹ đạo lái xe tự hành. Trên tập dữ liệu nuScenes, các mô hình được đánh giá thông qua sai số quỹ đạo L2 (L2 trajectory error) và tỷ lệ va chạm (Collision Rate) tại các mốc thời gian 1s, 2s, 3s cũng như giá trị trung bình (Avg.) của chúng.

## Bảng So sánh Hiệu năng các Mô hình trên nuScenes

| Mô hình / Biến thể | L2 (1s) | L2 (2s) | L2 (3s) | L2 (Avg.) | Collision (%) (1s) | Collision (%) (2s) | Collision (%) (3s) | Collision (%) (Avg.) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **UniAD** | 0.48 | 0.96 | 1.65 | 1.03 | 0.05 | 0.17 | 0.71 | 0.31 |
| **VAD-Base** | 0.54 | 1.15 | 1.98 | 1.22 | 0.04 | 0.39 | 1.17 | 0.53 |
| **GenAD** | 0.36 | 0.83 | 1.55 | 0.91 | 0.06 | 0.23 | 1.00 | 0.43 |
| **Doe-1** | 0.50 | 1.18 | 2.11 | 1.26 | 0.04 | 0.37 | 1.19 | 0.53 |
| **Epona $\dagger$** | 0.61 | 1.17 | 1.98 | 1.25 | 0.01 | 0.22 | 0.85 | 0.36 |
| **DriveLaW $\dagger$** | 0.44 | 1.10 | 1.91 | 1.15 | 0.15 | 0.10 | 0.48 | 0.24 |
| **DriveVLA-W0 $\dagger$** | 0.43 | 1.26 | 2.60 | 1.43 | 0.22 | 0.66 | 1.42 | 0.77 |
| **PWM $\dagger$** | 2.06 | 3.91 | 6.00 | 3.99 | 0.12 | 0.15 | 0.86 | 0.36 |
| **Ours $\dagger$ (nuScenes Zero-Shot)** | 0.31 | 0.80 | 1.57 | 0.89 | 0.07 | 0.13 | 0.27 | 0.16 |

## Chi tiết các Kết quả Bổ sung
Ngoài bảng tổng hợp toàn diện trên, một số kết quả tiêu biểu khác ghi nhận trên nuScenes bao gồm:
- **GenAD**: Đạt L2 error trung bình $0.91\text{ m}$ và Collision Rate trung bình $0.43\%$.
- **DriveLaW**: Đạt L2 error trung bình $1.15\text{ m}$ và Collision Rate trung bình $0.24\%$.