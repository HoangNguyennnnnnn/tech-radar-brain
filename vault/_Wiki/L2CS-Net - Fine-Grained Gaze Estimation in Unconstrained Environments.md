---
type: note
tags:
- type/note
sources: []
updated: '2026-10-03'
status: draft
source_count: 0
---

# L2CS-Net - Fine-Grained Gaze Estimation in Unconstrained Environments

---
tags: [paper, computer-vision, gaze-estimation, CNN, deep-learning, classification-regression, ResNet, unconstrained]
aliases: [L2CS-Net, L2CS Net, Log Softmax Classification and Soft Regression]
date: 2022
---

# L2CS-Net: Fine-Grained Gaze Estimation in Unconstrained Environments

## Metadata

| Field | Value |
|---|---|
| **Authors** | Ahmed A. Abdelrahman, Thorsten Hempel, Aly Khalifa, Ayoub Al-Hamadi |
| **Venue** | arXiv 2022 (arXiv:2203.03339) |
| **Ngày** | 7 March 2022 |
| **Code** | [github.com/Ahmednull/L2CS-Net](https://github.com/Ahmednull/L2CS-Net) |
| **Keywords** | Gaze Estimation, CNN, Classification + Regression, Bin-based, Unconstrained |

## 1. Tổng quan (Abstract)

L2CS-Net (**L**og Softmax **C**lassification and **S**oft Regression **Net**work) là mô hình CNN dùng cho **fine-grained gaze estimation** trong môi trường không kiểm soát (in-the-wild). Ý tưởng cốt lõi:

1. **Tách riêng** việc dự đoán yaw và pitch thành 2 nhánh độc lập
2. **Kết hợp classification + regression** (bin-based) để đạt độ chính xác cao
3. Sử dụng **hai loss functions đồng nhất**, mỗi loss cho một góc

**Kết quả:** Đạt SOTA với **3.92°** trên MPIIGaze và **10.41°** trên Gaze360 (Front 180°).

## 2. Motivation & Vấn đề

### 2.1 Thách thức của Gaze Estimation In-the-Wild
- **Eye appearance** đa dạng giữa các cá nhân (màu mắt, hình dạng, kính...)
- **Điều kiện ánh sáng** thay đổi liên tục
- **Head pose** đa dạng và cực đoan
- **Gaze direction** phân bố rộng (toàn bộ 360°)

### 2.2 Hạn chế của phương pháp trước đó

| Phương pháp | Vấn đề |
|---|---|
| **Pure Regression** (L1/L2 trực tiếp) | Khó hội tụ, nhạy cảm với outliers, thiếu robust |
| **Joint yaw+pitch prediction** | Hai góc coupling lẫn nhau, giảm accuracy per-angle |
| **Eye-only input** | Thiếu context từ full face |

### 2.3 Insight chính
- **Classification** giúp mô hình học được "vùng lân cận" (neighborhood) của gaze direction → robust hơn
- **Regression** giúp tinh chỉnh (fine-tune) trong vùng đó → chính xác hơn
- **Tách yaw/pitch** cho phép tối ưu từng góc độc lập → cải thiện per-angle accuracy

## 3. Kiến trúc mô hình (Architecture)

### 3.1 Tổng quan Pipeline

```
Face Image (224×224) → ResNet-50 Backbone (ImageNet pretrained)
                              ↓
                     Shared Feature Maps
                      ↙              ↘
            FC Head (Yaw)       FC Head (Pitch)
               ↓                      ↓
     Softmax → 90 bins       Softmax → 90 bins
               ↓                      ↓
     Expectation → ŷaw       Expectation → p̂itch
               ↓                      ↓
        Loss_yaw                Loss_pitch
    (CE + β·MSE)            (CE + β·MSE)
```

### 3.2 Các thành phần chi tiết

#### a) Backbone: ResNet-50 (ImageNet Pretrained)
- Sử dụng **ResNet-50** pretrained trên ImageNet làm feature extractor
- Input: Face crop kích thước **224×224×3** (RGB)
- Normalization: ImageNet statistics
  - Mean: $[0.485, 0.456, 0.406]$
  - Std: $[0.229, 0.224, 0.225]$
- Output: Shared feature representation cho cả hai nhánh

#### b) Two-Branch Architecture (Kiến trúc hai nhánh)

Đây là **đóng góp thiết kế quan trọng nhất**:

- **Nhánh Yaw:** FC layer riêng, dự đoán góc yaw (ngang)
- **Nhánh Pitch:** FC layer riêng, dự đoán góc pitch (dọc)
- Hai nhánh **chia sẻ backbone** nhưng **FC heads hoàn toàn độc lập**
- Mỗi nhánh output **90 bins** (probability distribution)

> **Tại sao tách riêng?** Yaw và pitch có tính chất phân bố khác nhau, coupling chúng trong 1 regression head gây nhiễu lẫn nhau. Tách riêng cho phép tối ưu hóa từng góc.

#### c) Bin-Based Classification (Phân loại theo bins)

**Cách chia bins:**
- Phạm vi góc: $[-180°, +180°]$ (toàn bộ 360°)
- Số bins: $N = 90$
- Độ phân giải: $\frac{360°}{90} = 4°$ mỗi bin
- Mỗi bin $i$ có center value $c_i$

**Classification output:**
- Mỗi nhánh output vector $\mathbf{p} \in \mathbb{R}^{90}$ qua **Softmax**
- $p_i$ = xác suất gaze angle rơi vào bin thứ $i$

#### d) Expectation (Soft Regression) — Tính góc liên tục

Từ probability distribution, tính **expected value** để có góc liên tục:

$$\hat{\theta} = \sum_{i=0}^{N-1} p_i \cdot c_i$$

Trong đó:
- $N = 90$ (số bins)
- $p_i$ = xác suất từ Softmax cho bin $i$
- $c_i$ = giá trị trung tâm của bin $i$
- $\hat{\theta}$ = góc dự đoán liên tục (continuous)

> **Ưu điểm:** So với hard argmax (chọn bin có xác suất cao nhất → rời rạc), soft expectation cho kết quả **liên tục và khả vi** (differentiable) → train được bằng backpropagation.

### 3.3 Tên gọi L2CS

- **L** = **L**og Softmax (trong classification branch)
- **2** = **2** nhánh (yaw + pitch tách riêng)
- **C** = **C**lassification
- **S** = **S**oft regression (expectation)

## 4. Loss Function (Chi tiết)

### 4.1 Combined Loss cho mỗi góc

Mỗi góc (yaw, pitch) sử dụng **cùng một dạng loss**:

$$\mathcal{L}_{\text{angle}} = \mathcal{L}_{\text{cls}} + \beta \cdot \mathcal{L}_{\text{reg}}$$

#### Classification Loss (Cross-Entropy)
$$\mathcal{L}_{\text{cls}} = H(y_{\text{bin}}, \hat{p}) = -\sum_{i=0}^{N-1} y_i \log(\hat{p}_i)$$

- $y_{\text{bin}}$: Ground truth bin label (one-hot)
- $\hat{p}$: Predicted probability distribution
- Mục đích: Học **vùng lân cận** đúng của gaze angle

#### Regression Loss (MSE)
$$\mathcal{L}_{\text{reg}} = \text{MSE}(\theta_{\text{gt}}, \hat{\theta}) = (\theta_{\text{gt}} - \hat{\theta})^2$$

- $\theta_{\text{gt}}$: Ground truth angle (continuous)
- $\hat{\theta}$: Predicted angle từ expectation
- Mục đích: **Tinh chỉnh** dự đoán trong vùng lân cận

#### Tổng Loss
$$\mathcal{L}_{\text{total}} = \mathcal{L}_{\text{yaw}} + \mathcal{L}_{\text{pitch}} = (\mathcal{L}_{\text{cls}}^{\text{yaw}} + \beta \cdot \mathcal{L}_{\text{reg}}^{\text{yaw}}) + (\mathcal{L}_{\text{cls}}^{\text{pitch}} + \beta \cdot \mathcal{L}_{\text{reg}}^{\text{pitch}})$$

### 4.2 Hyperparameter $\beta$ (Regression Coefficient)

| $\beta$ | Ý nghĩa | Ảnh hưởng |
|---|---|---|
| $\beta = 0$ | Chỉ classification | Kết quả rời rạc, accuracy thấp |
| $\beta = 1$ | Cân bằng | Tốt trên Gaze360 (**10.41°**) |
| $\beta = 2$ | Thiên về regression | Tốt trên MPIIGaze (**3.92°**) |
| $\beta \to \infty$ | Chỉ regression | Giống pure regression, mất ưu điểm classification |

> **Key finding:** $\beta$ tối ưu **phụ thuộc dataset** — MPIIGaze tốt với $\beta=2$, Gaze360 tốt với $\beta=1$.

## 5. Training Details

### 5.1 Hyperparameters

| Parameter | Value |
|---|---|
| **Optimizer** | Adam |
| **Learning Rate** | $1 \times 10^{-5}$ |
| **Epochs** | 50 |
| **Batch Size** | 16 |
| **Backbone** | ResNet-50 (ImageNet pretrained) |
| **Input Size** | 224 × 224 |
| **Number of Bins** | 90 |
| **Bin Resolution** | 4° per bin |

### 5.2 Data Preprocessing
1. **Face Detection:** Detect và crop vùng khuôn mặt (có thể dùng MediaPipe hoặc RetinaFace)
2. **Resize:** Crop face → 224×224
3. **Normalize:** ImageNet mean/std normalization
4. **Gaze Normalization:** Theo quy trình chuẩn (Sugano et al.) — warp vào normalized camera space

### 5.3 Evaluation Protocol
- **MPIIGaze:** Leave-one-person-out cross-validation (15 folds)
- **Gaze360:** Train/test split chuẩn
  - **Front 180°:** Chỉ đánh giá trên samples có head pose trong 180° phía trước
  - **Front Facing:** Samples có head pose trong 20° phía trước
- **Metric:** Mean Angular Error (°)

## 6. Kết quả thực nghiệm

### 6.1 MPIIGaze — Leave-One-Subject-Out

| Method | Angular Error (°) |
|---|---|
| [[iTracker]] (AlexNet) | 5.6° |
| [[It's Written All Over Your Face - Full-Face Appearance-Based Gaze Estimation\|Full-Face]] (Zhang et al.) | 4.8° |
| FARE-Net | 4.3° |
| CA-Net | 4.1° |
| AGE-Net | 4.09° |
| **L2CS-Net ($\beta=1$)** | **3.96°** |
| **L2CS-Net ($\beta=2$)** | **3.92°** ✅ |

### 6.2 Gaze360

| Method | Front 180° | Front Facing |
|---|---|---|
| Gaze360 (LSTM baseline) | 11.4° | 11.1° |
| [[Gaze Estimation using Transformer\|GazeTR-Hybrid]] | 10.62° | — |
| **L2CS-Net ($\beta=1$)** | **10.41°** ✅ | **9.02°** ✅ |
| L2CS-Net ($\beta=2$) | 10.54° | 9.13° |

### 6.3 Ablation Study — Ảnh hưởng của $\beta$

| $\beta$ | MPIIGaze (°) | Gaze360 Front 180° (°) |
|---|---|---|
| 0 (cls only) | Cao hơn | Cao hơn |
| 1 | 3.96 | **10.41** |
| 2 | **3.92** | 10.54 |

**Phân tích:**
- MPIIGaze (phạm vi gaze hẹp, dữ liệu đồng đều) → regression quan trọng hơn → $\beta=2$
- Gaze360 (phạm vi gaze rộng, đa dạng) → classification quan trọng hơn → $\beta=1$

### 6.4 Ablation — Tách riêng vs. Joint prediction
- **Tách riêng yaw/pitch** (proposed): Tốt hơn đáng kể
- **Joint prediction** (baseline): Hai góc interfere lẫn nhau, giảm accuracy

## 7. Đóng góp chính (Key Contributions)

1. **Bin-based classification + soft regression:** Kết hợp classification (robust) và regression (precise) cho gaze estimation
2. **Two-branch architecture:** Tách riêng yaw/pitch prediction để tối ưu per-angle accuracy
3. **Dual identical losses:** Hai loss đồng nhất (một cho mỗi góc) cải thiện network learning
4. **State-of-the-art:** Đạt SOTA trên MPIIGaze (3.92°) và Gaze360 (10.41°)
5. **Open-source:** Code và models được public

## 8. So sánh với các phương pháp khác

| Tiêu chí | Full-Face (2017) | GazeTR-Hybrid (2022) | **L2CS-Net (2022)** |
|---|---|---|---|
| **Backbone** | CNN (5-6 layers) | ResNet-18 + Transformer | ResNet-50 |
| **Attention** | Spatial weights | Self-attention | Không có |
| **Prediction** | Direct regression | Direct regression | **Cls + Soft Reg** |
| **Yaw/Pitch** | Joint | Joint | **Separate** |
| **Loss** | L1/L2 | L2 (MSE) | **CE + β·MSE** |
| **MPIIGaze** | ~4.8° | 4.00° | **3.92°** |
| **Gaze360** | — | 10.62° | **10.41°** |
| **Approach** | Full face input | CNN→Transformer | Bin classification |

## 9. Hạn chế & Hướng phát triển

### Hạn chế
- $\beta$ **phụ thuộc dataset** → cần tune riêng cho mỗi dataset
- Số bins ($N=90$) là **fixed** → không adaptive theo gaze range thực tế
- Chưa sử dụng **Transformer** hay **attention mechanism** → có thể cải thiện thêm
- Chưa đánh giá trên một số datasets quan trọng (ETH-XGaze, RT-Gene)
- Phụ thuộc vào **face detection** chính xác (preprocessing)

### Hướng phát triển
- Kết hợp L2CS-Net với Transformer (e.g., thêm self-attention sau ResNet)
- Adaptive bin resolution (bins nhỏ hơn ở vùng gaze phổ biến)
- Multi-task learning: gaze + head pose + facial landmarks
- Lightweight backbone cho edge devices (MobileNet, EfficientNet)

## 10. Connections

- **So sánh với:** [[It's Written All Over Your Face - Full-Face Appearance-Based Gaze Estimation]], [[Gaze Estimation using Transformer]], [[iTracker]]
- **Backbone:** [[CNN Architecture]], [[AlexNet]] → ResNet-50 (evolution)
- **Concept:** [[Appearance-Based Gaze Estimation]]
- **Datasets:** [[MPIIGaze]], Gaze360
- **Related ideas:** Bin-based prediction cũng dùng trong **head pose estimation** (e.g., HopeNet, 6DRepNet)

## 11. Takeaways cho nghiên cứu

> **Bài học 1:** Classification + Regression (hybrid loss) thường tốt hơn pure regression cho angle prediction tasks

> **Bài học 2:** Tách riêng các dimensions (yaw/pitch) cho phép tối ưu từng thành phần

> **Bài học 3:** Expectation trick (soft argmax) là cách hiệu quả để chuyển từ discrete bins → continuous output mà vẫn differentiable

## 12. Trích dẫn (Citation)

```bibtex
@article{abdelrahman2022l2cs,
  title={L2CS-Net: Fine-Grained Gaze Estimation in Unconstrained Environments},
  author={Abdelrahman, Ahmed A and Hempel, Thorsten and Khalifa, Aly and Al-Hamadi, Ayoub},
  journal={arXiv preprint arXiv:2203.03339},
  year={2022}
}
```

## Liên quan
- [[FGI-Net (Lightweight Gaze Estimation Model)]]