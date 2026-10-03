---
type: concept
tags:
- type/note
sources:
- 2026-10-03_Convolutional_neural_network_-_Wikipedia
updated: '2026-10-03'
status: draft
source_count: 1
aliases:
- Convolutional Neural Network
- ConvNet
- CNN
summary: 'Mạng tích chập: convolution + pooling trích đặc trưng không gian phân cấp;
  các kiến trúc mốc LeNet, AlexNet, VGG, GoogLeNet, ResNet.'
---

# CNN Architecture

## Tổng quan

Convolutional Neural Network (CNN) là kiến trúc mạng neural chuyên biệt cho xử lý dữ liệu có **cấu trúc grid** (ảnh, video, audio). CNN sử dụng phép **convolution** thay vì fully-connected để trích xuất đặc trưng spatial hierarchically.

## Các thành phần cơ bản

1. **Convolutional Layer:** Trích xuất local features bằng learnable filters/kernels
2. **Pooling Layer:** Giảm chiều spatial (max pooling, average pooling)
3. **Activation Function:** Thường dùng ReLU, ELU, etc.
4. **Batch Normalization:** Chuẩn hóa activations
5. **Fully Connected Layer:** Classification hoặc regression head

## Kiến trúc nổi bật

| Architecture | Năm | Depth | Đặc điểm |
|---|---|---|---|
| LeNet-5 | 1998 | 5 layers | Pionner, digit recognition |
| AlexNet | 2012 | 8 layers | ImageNet breakthrough, ReLU, Dropout |
| VGGNet | 2014 | 16-19 layers | Small 3×3 filters |
| GoogLeNet | 2014 | 22 layers | Inception modules |
| ResNet | 2015 | 50-152 layers | Skip connections, residual learning |

## Ứng dụng trong Gaze Estimation

- Trích xuất features từ ảnh mắt hoặc khuôn mặt
- Backbone cho [[Appearance-Based Gaze Estimation]]
- Kết hợp với [[Attention Mechanism]] (spatial weights) trong [[Full-Face Gaze Estimation (Spatial Weights CNN)]]

## Liên kết

- **Related:** [[AlexNet]], [[Attention Mechanism]], [[Appearance-Based Gaze Estimation]]