---
type: note
tags:
- type/note
sources: []
updated: '2026-10-01'
status: draft
source_count: 0
---

# EYEDIAP

---
tags: [dataset, gaze-estimation, benchmark, computer-vision]
aliases: [EYEDIAP Dataset, Eye-DIAP]
---

# EYEDIAP

## Tổng quan

EYEDIAP (EYE Dataset for the Interaction Analysis of People) là một dataset cho bài toán **gaze estimation** và **head pose estimation**, được thu thập trong môi trường **phòng lab có kiểm soát**.

## Thông tin chính

| Field | Value |
|---|---|
| **Tổ chức** | Idiap Research Institute |
| **Năm** | 2014 |
| **Điều kiện** | Phòng lab, kiểm soát ánh sáng |
| **Nội dung** | Video sequences với nhiều điều kiện ánh sáng và head pose |
| **Ground truth** | 3D gaze target positions |

## Đặc điểm

- Cung cấp cả **RGB video** và **depth data**
- Nhiều **điều kiện ánh sáng** khác nhau (ambient, direct, mixed)
- Đa dạng **head pose** bao gồm cả extreme poses
- Cho phép đánh giá robustness của phương pháp gaze estimation
- Bổ sung cho [[MPIIGaze]] vì cung cấp dữ liệu trong điều kiện kiểm soát

## Liên kết

- **Sử dụng trong:** [[It's Written All Over Your Face - Full-Face Appearance-Based Gaze Estimation]]
- **Related:** [[MPIIGaze]], Appearance-Based Gaze Estimation

## Liên quan
- [[iTracker]]