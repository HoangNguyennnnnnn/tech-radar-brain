---
type: concept
tags:
- type/note
sources:
- 2026-10-03_Attention_machine_learning_-_Wikipedia
- 2026-10-03_arxiv_161108860_Its_Written_All_Over_Your_Face
- 2026-10-03_arxiv_241118064_Lightweight_Gaze_Estimation_Mo
updated: '2026-12-06'
status: draft
source_count: 3
aliases:
- Attention
- Self-Attention
- Spatial Attention
summary: 'Cơ chế cho mạng tập trung có chọn lọc vào phần quan trọng của input: spatial,
  channel, self- và cross-attention.'
---

# Attention Mechanism

## Tổng quan

Attention Mechanism là cơ chế cho phép mô hình neural network **tập trung có chọn lọc** vào các phần quan trọng của input, thay vì xử lý tất cả thông tin đồng đều.

## Các loại Attention

### 1. Spatial Attention
Cơ chế chú ý không gian (Spatial Attention Module - SAM) là một thành phần bổ trợ tập trung vào việc xác định các vùng không gian quan trọng (vị trí "ở đâu") trên bản đồ đặc trưng để tối ưu hóa khả năng trích xuất thông tin.

- **Vai trò:** Trong lĩnh vực thị giác máy tính và [[CNN Architecture]], Spatial Attention đóng vai trò bổ trợ cho [[Channel Attention]]. Trong khi chú ý kênh tập trung vào việc xác định "cái gì" (what) là quan trọng, Spatial Attention tập trung vào việc xác định "vị trí nào" (where) trên ảnh chứa các thông tin then chốt. Cơ chế này đặc biệt hữu ích trong các tác vụ như [[Appearance-Based Gaze Estimation]], giúp mô hình tập trung vào các vùng đặc trưng như mắt hoặc khuôn mặt trong các [[Gaze Estimation Datasets]].
- **Cơ chế hoạt động:** Module này nén thông tin dọc theo trục kênh (channel axis) thông qua các phép toán gộp (pooling), sau đó sử dụng một lớp tích chập để tạo ra bản đồ chú ý không gian.
- **Công thức:**
  \[M_{s}(F)=\sigma(f^{7\times 7}([AvgPool(F);MaxPool(F)]))\]
  Trong đó:
    - $F$: Bản đồ đặc trưng đầu vào (input feature map).
    - $AvgPool(F)$ và $MaxPool(F)$: Các phép toán gộp trung bình và gộp cực đại được thực hiện dọc theo chiều kênh để tổng hợp thông tin không gian.
    - $[;]$: Phép nối (concatenation) các bản đồ đặc trưng đã gộp lại với nhau.
    - $f^{7\times 7}$: Một lớp tích chập với kích thước hạt nhân (kernel size) là $7 \times 7$ để trích xuất mối quan hệ không gian cục bộ.
    - $\sigma$: Hàm kích hoạt Sigmoid nhằm tạo ra các trọng số chú ý nằm trong khoảng $[0, 1]$.
- **Ví dụ:** Spatial weights trong [[Full-Face Gaze Estimation (Spatial Weights CNN)]]. Sinh ra weight map $W$ áp dụng element-wise lên feature tensor: $V = U \odot W$.

### 2. Channel Attention
- Tập trung vào **kênh feature** quan trọng (xác định "cái gì" - what).
- Ví dụ: Squeeze-and-Excitation Networks (SE-Net).

### 3. Self-Attention
- Mỗi vị trí attend đến tất cả vị trí khác trong cùng sequence.
- Nền tảng của kiến trúc **[[Transformer (deep learning)|Transformer]]**.
- Công thức: $\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$

### 4. Cross-Attention
- Attend giữa hai nguồn thông tin khác nhau (e.g., text-to-image).

## Ứng dụng

- **NLP:** Transformer, BERT, GPT.
- **[[Thị giác Máy tính|Computer Vision]]:** Vision Transformer (ViT), DETR.
- **Gaze Estimation:** 
    - Spatial weights cho full-face input trong [[Full-Face Gaze Estimation (Spatial Weights CNN)]].
    - **[[FGI-Net (Lightweight Gaze Estimation Model)]]**: Tích hợp Spatial Attention để tập trung vào các vùng quan trọng, hỗ trợ [[Global Information Fusion module]] đạt hiệu suất cao với chi phí thấp.
    - **[[FR-Net]]**: Áp dụng các biến thể chú ý không gian để xử lý đặc trưng đa mức độ, tối ưu hóa kết quả trong các [[Gaze Estimation Benchmark Results (MPIIGaze & Gaze360)]].
- **Kiến trúc SOTA khác:** **[[Res_CBAM]]** sử dụng Spatial Attention kết hợp tuần tự với Channel Attention để tinh chỉnh đặc trưng qua các khối dư (residual blocks).
- **Object Detection, Segmentation, Generation...**

## Liên kết

- **Ứng dụng trong:** [[Full-Face Gaze Estimation (Spatial Weights CNN)]]
- **Related:** [[CNN Architecture]], [[Appearance-Based Gaze Estimation]]

## Liên quan
- [[Attention Is All You Need]]
- [[Kiến trúc Transformer và Biểu diễn Token]]
- [[Cơ chế Attention và Tối ưu hóa Vector trong Transformer]]
- [[Res_CBAM]]
- [[FGI-Net (Lightweight Gaze Estimation Model)]]
- [[FR-Net]]