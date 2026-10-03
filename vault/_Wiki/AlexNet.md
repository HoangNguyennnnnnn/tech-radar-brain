---
type: entity
tags:
- type/note
sources:
- 2026-10-03_AlexNet_-_Wikipedia
updated: '2026-10-03'
status: draft
source_count: 1
aliases:
- Alex Net
summary: CNN 8 lớp (5 conv + 3 FC, ~60 triệu tham số) thắng ILSVRC 2012; phổ biến
  ReLU, dropout, huấn luyện trên GPU.
---

# AlexNet

## Tổng quan

AlexNet là kiến trúc [[CNN Architecture]] đã **cách mạng hóa** lĩnh vực [[Thị giác Máy tính|computer vision]] khi giành chiến thắng tại cuộc thi **ImageNet Large Scale Visual Recognition Challenge (ILSVRC) 2012** với khoảng cách lớn so với phương pháp thứ hai.

## Thông tin

| Field | Value |
|---|---|
| **Tác giả** | Alex Krizhevsky, Ilya Sutskever, Geoffrey Hinton |
| **Năm** | 2012 |
| **Venue** | NeurIPS 2012 |
| **Depth** | 8 layers (5 conv + 3 FC) |
| **Parameters** | ~60 million |

## Kiến trúc

```
Input (227×227×3) → Conv1 → Pool1 → Conv2 → Pool2 → Conv3 → Conv4 → Conv5 → Pool5 → FC6 → FC7 → FC8 → Softmax
```

## Đóng góp chính

1. **ReLU activation:** Thay thế sigmoid/tanh, training nhanh hơn nhiều
2. **Dropout:** Regularization technique, giảm overfitting
3. **Data Augmentation:** Random crops, flips, color jittering
4. **GPU Training:** Song song trên 2 GPUs
5. **Local Response Normalization (LRN)**

## Ảnh hưởng

- Mở đầu kỷ nguyên **deep learning trong computer vision**
- Làm nền tảng cho các kiến trúc sau: VGG, GoogLeNet, ResNet
- Được dùng làm backbone trong nhiều ứng dụng bao gồm [[iTracker]] cho gaze estimation

## Liên kết

- **Dùng trong:** iTracker
- **Related:** [[CNN Architecture]], [[Full-Face Gaze Estimation (Spatial Weights CNN)]]

## Citation

```bibtex
@inproceedings{krizhevsky2012imagenet,
  title={ImageNet classification with deep convolutional neural networks},
  author={Krizhevsky, Alex and Sutskever, Ilya and Hinton, Geoffrey E},
  booktitle={NeurIPS},
  year={2012}
}
```