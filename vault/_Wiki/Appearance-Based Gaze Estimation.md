---
type: concept
tags:
- type/note
sources:
- 2026-10-03_arxiv_150402863_Appearance-Based_Gaze_Estimati
updated: '2026-10-03'
status: draft
source_count: 1
aliases:
- Appearance-based gaze
- Gaze estimation from appearance
summary: Ước lượng hướng nhìn trực tiếp từ ảnh mắt/mặt bằng học máy, thay cho mô hình
  hình học đồng tử–giác mạc; chạy được với webcam thường.
---

# Appearance-Based Gaze Estimation

## Tổng quan

Appearance-Based Gaze Estimation là hướng tiếp cận **ước lượng hướng nhìn** (gaze) trực tiếp từ **ảnh gốc** (raw images) của mắt hoặc khuôn mặt, thay vì dựa vào các đặc trưng hình học (geometric features) như vị trí đồng tử, phản xạ giác mạc.

## So sánh hai hướng tiếp cận

| Tiêu chí | Model-Based | Appearance-Based |
|---|---|---|
| **Input** | Geometric features (pupil, glint) | Raw image pixels |
| **Thiết bị** | Thường cần IR camera, đèn hồng ngoại | Webcam thông thường |
| **Độ chính xác** | Cao (trong lab) | Cải thiện liên tục, tốt in-the-wild |
| **Flexibility** | Hạn chế | Cao, hoạt động in-the-wild |
| **Phụ thuộc calibration** | Nhiều | Ít hơn (person-independent possible) |

## Phương pháp phổ biến

### Input types
1. **Eye-only:** Chỉ dùng ảnh cắt vùng mắt
2. **Face + Eyes:** Kết hợp ảnh mặt và ảnh mắt (e.g., [[iTracker]])
3. **Full-face:** Dùng toàn bộ ảnh khuôn mặt (e.g., [[Full-Face Gaze Estimation (Spatial Weights CNN)]])

### Kiến trúc
- **Traditional:** HOG, LBP features + SVR/Random Forest
- **Deep Learning:** [[CNN Architecture]], ResNet, VGG với regression head
- **[[Attention Mechanism|Attention]]-based:** Attention Mechanism để focus vào vùng quan trọng

## Benchmark Datasets

- [[MPIIGaze]] — In-the-wild, laptop users
- [[EYEDIAP]] — Lab-controlled, multi-condition
- GazeCapture — Mobile devices
- ETH-XGaze — Large-scale, extreme gaze ranges

## Liên kết

- **Papers:** [[Full-Face Gaze Estimation (Spatial Weights CNN)]]
- **Related:** CNN Architecture, Attention Mechanism

## Liên quan
- [[FGI-Net (Lightweight Gaze Estimation Model)]]
- [[Thị giác Máy tính]]