---
type: concept
tags:
- type/note
sources:
- 2026-10-03_arxiv_210514424_Gaze_Estimation_using_Transfor
updated: '2026-10-03'
status: draft
source_count: 1
aliases:
- GazeTR-Hybrid
- GazeTR-Pure
- Gaze Transformer
- Gaze Estimation using Transformer
summary: 'Gaze estimation bằng Transformer (Cheng & Lu): GazeTR-Hybrid = ResNet-18
  + encoder Transformer, 11.4M tham số, MPIIFaceGaze 4.00°.'
---

# GazeTR

## Metadata

| Field | Value |
|---|---|
| **Authors** | Yihua Cheng, Feng Lu |
| **Venue** | ICPR 2022 (International Conference on Pattern Recognition) |
| **ArXiv** | arXiv:2105.14424 (May 2021) |
| **Code** | [github.com/yihuacheng/GazeTR](https://github.com/yihuacheng/GazeTR) |
| **Keywords** | Gaze Estimation, Transformer, CNN-Transformer Hybrid, Vision Transformer |

## 1. Tổng quan (Abstract)

Bài báo **đánh giá một cách có hệ thống** hiệu quả của [[Transformer (deep learning)|kiến trúc Transformer]] trong bài toán gaze estimation. Hai kiến trúc được khảo sát:

1. **GazeTR-Pure:** Vision Transformer (ViT) thuần túy
2. **GazeTR-Hybrid:** Kết hợp CNN + Transformer

**Kết quả chính:** GazeTR-Hybrid **vượt trội đáng kể** so với GazeTR-Pure trên tất cả benchmark, đạt SOTA với ít parameters hơn. Điều này chứng minh rằng sự kết hợp CNN (local features) + Transformer (global dependencies) là hiệu quả nhất cho gaze estimation.

## 2. Motivation & Vấn đề

### 2.1 Bối cảnh
- Transformer đã chứng minh hiệu quả trong nhiều bài toán [[Thị giác Máy tính|computer vision]] (ViT, DETR, Swin Transformer...)
- Tuy nhiên, **chưa có nghiên cứu hệ thống** đánh giá Transformer cho gaze estimation
- Câu hỏi: Transformer có thể thay thế hoặc bổ sung CNN trong gaze estimation không?

### 2.2 Hạn chế của phương pháp hiện tại
- **CNN-only methods** (e.g., [[Full-Face Gaze Estimation (Spatial Weights CNN)]]):
  - Tốt ở trích xuất **local features** (cạnh, texture, chi tiết mắt)
  - Hạn chế trong việc nắm bắt **long-range dependencies** giữa các vùng xa nhau trên khuôn mặt
  - Receptive field tăng chậm qua các layers
- **Pure Transformer:**
  - Tốt ở **global context** nhưng thiếu inductive bias của convolution
  - Cần rất nhiều dữ liệu (data-hungry)
  - Tốn parameters

### 2.3 Insight chính
- **Kết hợp tốt nhất cả hai thế giới:** CNN cho local features + Transformer cho global relationships
- Self-attention giúp mô hình học được mối quan hệ giữa các vùng mặt xa nhau (e.g., mắt trái ↔ mắt phải, mắt ↔ hướng đầu)

## 3. Kiến trúc mô hình (Architecture)

### 3.1 GazeTR-Pure (Pure Vision Transformer)

```
Face Image → Patch Splitting → Linear Projection → [CLS] + Positional Encoding → Transformer Encoder → Gaze Direction
```

- Theo kiến trúc **ViT** chuẩn
- Chia ảnh thành patches, mỗi patch được linear project thành token
- Sử dụng `[CLS]` token để aggregate thông tin
- **Vấn đề:** ~104M parameters, cần rất nhiều data, performance kém

### 3.2 GazeTR-Hybrid (CNN + Transformer) ⭐

Đây là kiến trúc chính và đóng góp cốt lõi:

```
Face Image (224×224) → ResNet-18 Backbone → Feature Map (7×7×512) → 1×1 Conv (7×7×32) → Flatten (7×7 token × 32 chiều) → Transformer Encoder (6 layers) → FC Layer → Gaze Direction (yaw, pitch)
```

#### a) CNN Backbone (ResNet-18)
- Trích xuất **local spatial features** từ ảnh khuôn mặt
- Output: Feature map kích thước **7×7×512**
- Thêm **1×1 convolutional layer** để giảm channels: 512 → 32
- Kết quả: Feature map **7×7×32**

#### b) Token Embedding
- Feature map 7×7×32 được **flatten** thành **7×7 token** (mỗi token 32 chiều)
- Mỗi token tương ứng với một vùng spatial trên khuôn mặt
- Thêm **positional encoding** để giữ thông tin vị trí không gian

#### c) Transformer Encoder
- **6 layers** transformer encoder
- **8-head self-attention** trong mỗi layer
- **MLP hidden size:** 512 (2-layer MLP trong mỗi transformer block)
- Self-attention cho phép mỗi token attend đến tất cả tokens khác → capture **long-range dependencies**

#### d) Gaze Regression Head
- Output của transformer đi qua **FC layer**
- Dự đoán **gaze direction** dưới dạng (yaw, pitch) hoặc 3D unit vector

### 3.3 So sánh kiến trúc

| Thành phần | GazeTR-Pure | GazeTR-Hybrid |
|---|---|---|
| **Feature Extraction** | Patch + Linear Projection | ResNet-18 CNN |
| **Global Modeling** | Transformer Encoder | Transformer Encoder |
| **Parameters** | ~104M | **~11.4M** |
| **Local Features** | Yếu (không có conv) | Mạnh (ResNet-18) |
| **Global Context** | Có | Có |
| **Performance** | Kém nhất | **Tốt nhất** |

## 4. Training Details

### 4.1 Loss Function
- **L1-loss** (paper: "We use L1-loss as the loss function")
- Minimize angular error giữa predicted và ground truth gaze direction
- Gaze direction biểu diễn dưới dạng (yaw, pitch) angles

### 4.2 Pre-training Strategy
- Pre-training trên **ETH-XGaze** (large-scale dataset) cải thiện đáng kể performance
- Fine-tuning trên target datasets (MPIIGaze, Gaze360, etc.)
- Pre-training giúp Transformer học được representations tốt hơn với ít dữ liệu target

### 4.3 Evaluation
- **Metric:** Mean Angular Error (°) — càng thấp càng tốt
- Cross-dataset evaluation để đánh giá generalization

## 5. Kết quả thực nghiệm

### 5.1 Benchmark Comparison

| Method | Params | MPIIFaceGaze | Gaze360 | EyeDiap | RT-Gene |
|---|---|---|---|---|---|
| **GazeTR-Hybrid** | **11.4M** | **4.00°** | **10.62°** | **5.17°** | **6.55°** |
| GazeTR-Conv (CNN only) | 11.2M | 4.21° | 11.09° | 5.35° | 6.95° |
| ResNet-50 | 25.5M | 4.11° | 10.73° | 5.27° | 6.54° |
| GazeTR-Pure | ~104M | 4.74° | 13.58° | 5.72° | 8.06° |

### 5.2 Phân tích kết quả

1. **Hybrid >> Pure Transformer:**
   - GazeTR-Hybrid tốt hơn Pure trên **tất cả** datasets
   - Pure transformer thiếu local feature extraction → performance kém
   - Chứng minh inductive bias của CNN là cần thiết

2. **Hybrid > CNN-only:**
   - GazeTR-Hybrid tốt hơn cả ResNet-50 (nhiều params hơn) lẫn GazeTR-Conv
   - Transformer bổ sung khả năng **global context** mà CNN thiếu

3. **Parameter Efficiency:**
   - 11.4M params (Hybrid) vs 104M params (Pure) vs 25.5M (ResNet-50)
   - Hybrid đạt SOTA với ít parameters nhất

4. **Self-Attention Analysis:**
   - Visualization cho thấy self-attention học được cách liên kết giữa các vùng mắt và các vùng facial khác
   - Tokens ở vùng mắt attend mạnh đến nhau → consistent gaze representation

### 5.3 Ảnh hưởng của Pre-training
- Pre-training trên ETH-XGaze giúp cải thiện đáng kể performance trên tất cả datasets
- Đặc biệt quan trọng cho Transformer vì cần nhiều data để học attention patterns

## 6. Đóng góp chính (Key Contributions)

1. **Systematic Assessment:** Đánh giá có hệ thống đầu tiên về Transformer trong gaze estimation
2. **GazeTR-Pure vs GazeTR-Hybrid:** So sánh hai paradigm và chứng minh hybrid là tối ưu
3. **State-of-the-art:** Đạt SOTA trên nhiều benchmarks với architecture hiệu quả
4. **Self-attention analysis:** Phân tích cách self-attention hoạt động trong gaze estimation
5. **Open-source:** Release code và pre-trained models

## 7. So sánh với Full-Face Method

| Tiêu chí | Full-Face (Zhang et al. 2017) | GazeTR-Hybrid (2022) |
|---|---|---|
| **Backbone** | CNN (5-6 layers) | ResNet-18 + Transformer |
| **Attention** | Spatial weights (learned weight map) | Self-attention (multi-head) |
| **Global Context** | Hạn chế | Mạnh (Transformer) |
| **Approach** | Suppress/enhance spatial regions | Token-level attention across regions |
| **Era** | Pre-Transformer (2017) | Transformer era (2022) |

> **Tiến hóa:** Từ spatial weights (simple attention) → self-attention (Transformer) cho gaze estimation

## 8. Hạn chế & Hướng phát triển

### Hạn chế
- Vẫn cần pre-training trên large-scale dataset để đạt performance tốt
- Pure Transformer performance kém → chưa tận dụng hết tiềm năng
- Chưa khám phá các Transformer variants mới (Swin, DeiT, etc.)

### Hướng phát triển (đã xuất hiện sau 2022)
- **TGGNet (2026):** Transformer + Graph Neural Network cho facial landmarks
- **ARGaze (2026):** Autoregressive Transformer cho egocentric gaze
- **Gaze-LLE (2024):** Frozen foundation models (DINOv2) + lightweight decoder
- Tích hợp với larger foundation models (CLIP, DINOv2, MAE)

## 9. Connections

- **Builds on:** [[Attention Mechanism]], [[CNN Architecture]], [[Appearance-Based Gaze Estimation]]
- **So sánh với:** [[Full-Face Gaze Estimation (Spatial Weights CNN)]], [[iTracker]]
- **Datasets:** [[MPIIGaze]], [[EYEDIAP]], ETH-XGaze, Gaze360, RT-Gene
- **Kiến trúc nền:** [[AlexNet]] → ResNet-18 (evolution)

## 10. Trích dẫn (Citation)

```bibtex
@inproceedings{cheng2022gaze,
  title={Gaze estimation using transformer},
  author={Cheng, Yihua and Lu, Feng},
  booktitle={Proceedings of the 26th International Conference on Pattern Recognition (ICPR)},
  pages={3341--3347},
  year={2022},
  organization={IEEE}
}
```

## Liên quan
- [[FGI-Net (Lightweight Gaze Estimation Model)]]