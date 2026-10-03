---
type: note
tags:
- type/note
sources: []
updated: '2026-10-01'
status: draft
source_count: 0
---

# Attention Mechanism

---
tags: [concept, deep-learning, neural-network, attention]
aliases: [Attention, Self-Attention, Spatial Attention]
---

# Attention Mechanism

## Tổng quan

Attention Mechanism là cơ chế cho phép mô hình neural network **tập trung có chọn lọc** vào các phần quan trọng của input, thay vì xử lý tất cả thông tin đồng đều.

## Các loại Attention

### 1. Spatial Attention
- Tập trung vào **vùng không gian** cụ thể trên feature map
- Ví dụ: Spatial weights trong [[It's Written All Over Your Face - Full-Face Appearance-Based Gaze Estimation]]
- Sinh ra weight map $W$ áp dụng element-wise lên feature tensor: $V = U \odot W$

### 2. Channel Attention
- Tập trung vào **kênh feature** quan trọng (e.g., Squeeze-and-Excitation Networks)

### 3. Self-Attention
- Mỗi vị trí attend đến tất cả vị trí khác trong cùng sequence
- Nền tảng của kiến trúc **Transformer**
- Công thức: $\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$

### 4. Cross-Attention
- Attend giữa hai nguồn thông tin khác nhau (e.g., text-to-image)

## Ứng dụng

- **NLP:** Transformer, BERT, GPT
- **Computer Vision:** Vision Transformer (ViT), DETR
- **Gaze Estimation:** Spatial weights cho full-face input
- **Object Detection, Segmentation, Generation...**

## Liên kết

- **Ứng dụng trong:** [[It's Written All Over Your Face - Full-Face Appearance-Based Gaze Estimation]]
- **Related:** CNN Architecture, [[Appearance-Based Gaze Estimation]]

## Liên quan
- [[Attention Is All You Need]]
- [[Kiến trúc Transformer và Biểu diễn Token]]
- [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer]]