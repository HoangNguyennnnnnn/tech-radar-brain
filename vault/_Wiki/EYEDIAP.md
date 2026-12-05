---
type: entity
tags:
- type/note
sources:
- 2026-10-03_EYEDIAP_Idiap
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- EYEDIAP Dataset
- Eye-DIAP
summary: Dataset gaze + head pose của Idiap (2014), quay trong lab với RGB và depth,
  nhiều điều kiện đầu và mục tiêu nhìn.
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

- **Sử dụng trong:** [[Full-Face Gaze Estimation (Spatial Weights CNN)]]
- **Related:** [[MPIIGaze]], [[Appearance-Based Gaze Estimation]]

## Liên quan
- [[GazeCapture]]
- [[iTracker]]