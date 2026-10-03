---
source_count: 0
sources: []
status: archived
tags:
- type/note
type: note
updated: '2026-10-03'
---

> [!warning] ĐÃ LƯU TRỮ — KHÔNG DÙNG SỐ LIỆU Ở ĐÂY
> Trang này (Gemini viết 2026-10-01, không có nguồn) có nhiều số SAI so với paper: FLOPs 0.98G (đúng: 0.38G), bảng so sánh có phương pháp không có trong paper, công thức Res_CBAM sai. Bản đúng: [[FGI-Net (Lightweight Gaze Estimation Model)]].


# Lightweight Gaze Estimation Model Via Fusion Global Information

---
tags: [paper, computer-vision, gaze-estimation, lightweight, CNN, Swin-Transformer, EfficientNet, CBAM, hybrid-architecture]
aliases: [FGI-Net, Fusion Global Information Net, Lightweight Gaze FGI]
date: 2024
---

# Lightweight Gaze Estimation Model Via Fusion Global Information

## Metadata

| Field | Value |
|---|---|
| **Authors** | Zhang Cheng, Yanxia Wang |
| **Venue** | arXiv 2024 (arXiv:2411.18064) |
| **Ngày** | November 2024 |
| **Keywords** | Lightweight, Gaze Estimation, Global Information Fusion, CNN, Swin Transformer, EfficientNet, CBAM |

## 1. Tổng quan (Abstract)

FGI-Net (**F**usion **G**lobal **I**nformation **Net**work) là mô hình **lightweight** cho bài toán gaze estimation. Ý tưởng cốt lõi: **fuse global information trực tiếp vào CNN** thay vì phải stack nhiều lớp conv/pooling để gián tiếp mở rộng receptive field. Điều này giúp:
- Giảm **87.1% parameters** và **79.1% FLOPs** so với GazeCaps
- Hội tụ nhanh hơn (ít iterations hơn 25-37.5% so với GazeTR)
- Đạt accuracy cạnh tranh/SOTA trên 4 benchmark datasets

**Kết quả:** MPIIFaceGaze **3.74°**, EyeDiap **5.15°**, Gaze360 **10.50°**, RT-Gene **6.02°**

## 2. Motivation & Vấn đề

### 2.1 Hạn chế của các phương pháp hiện tại

| Phương pháp | Vấn đề |
|---|---|
| **CNN sâu** (ResNet-50...) | Parameters lớn, training lâu, convergence chậm |
| **Stacking conv+pooling** | Pooling gây mất thông tin, nhiều layers → nhiều params |
| **Pure Transformer** (ViT) | Thiếu inductive bias của CNN, cần large-scale dataset |
| **CNN+Transformer phức tạp** (FR-Net) | Tích hợp CNN+Transformer+FFT → inference chậm, hardware-dependent |
| **Lightweight models trước đó** (Dilated-Net) | Dilation rate cao → mất thông tin, giảm interpretability |

### 2.2 Insight chính

- CNN giỏi **local features** nhưng cần stack nhiều layers cho **global context** → tốn params
- Swin Transformer có **shift window mechanism** → global info với computational cost thấp
- **EfficientNet** đã chứng minh composite scaling (depth + width + resolution) hiệu quả
- **Kết hợp cả ba**: EfficientNet structure + CNN local features + Swin Transformer global info = lightweight + accurate

> **Key insight:** Thay vì stack conv/pooling để gián tiếp có global info, ta **trực tiếp fuse global info** qua shift window mechanism ở nhiều giai đoạn trong network.

## 3. Kiến trúc mô hình (Architecture) — Chi tiết đầy đủ

### 3.1 Tổng quan Pipeline

```
Face Image (224×224×3)
    ↓
┌─────────────────────────────────┐
│  Stage 1 (GIFM #1)             │
│  ├─ Module 1 (EfficientNet)    │  CNN local features
│  └─ Module 4 (Shift Window)    │  Global info fusion
│     Dropout = 0.09             │
├─────────────────────────────────┤
│  Stage 2 (GIFM #2)             │
│  ├─ Module 2 (EfficientNet)    │  CNN local features
│  └─ Module 4 (Shift Window)    │  Global info fusion
│     Dropout = 0.06             │
├─────────────────────────────────┤
│  Stage 3 (GIFM #3)             │
│  ├─ Module 3 (EfficientNet)    │  CNN local features
│  └─ Module 4 (Shift Window)    │  Global info fusion
│     Dropout = 0.03             │
│  (output: 16× downsampled,     │
│   channels = 112)              │
├─────────────────────────────────┤
│  Dimension Reduction           │
│  (channels 112 → 96,           │
│   32× downsampled)             │
├─────────────────────────────────┤
│  Module 5: Res_CBAM            │  Channel + Spatial Attention
├─────────────────────────────────┤
│  MLP Head                      │
│  (2 FC layers, hidden = 32)    │
│  → Gaze Direction (3D vector)  │
└─────────────────────────────────┘
```

### 3.2 Thành phần chi tiết

#### a) Global Information Fusion Module (GIFM) — Module cốt lõi

Mỗi Stage gồm **2 phần xen kẽ**:

**Phần CNN (Modules 1/2/3 — từ EfficientNet):**
- Cấu trúc giống các blocks tương ứng trong EfficientNet
- Sử dụng **Inverted Residual Bottleneck Blocks**:
  - Expand → Depthwise Separable Conv → Squeeze
  - Linear bottleneck (không dùng activation ở output)
- Trích xuất **local spatial features** hiệu quả
- Composite scaling (width + depth + resolution) theo EfficientNet

**Phần Transformer (Module 4 — Shift Window Mechanism):**
- Dựa trên **Swin Transformer** block
- **Shifted window self-attention** cho phép:
  - Tính attention trong local windows → giảm complexity
  - Shift windows giữa các layers → cross-window connections → **global information interaction**
- Mở rộng receptive field **mà không cần stack thêm conv/pooling**
- Thay thế vai trò của nhiều lớp pooling truyền thống

**Linear Decay Dropout (chống overfitting):**
- 3 GIFM modules sử dụng **dropout rate giảm dần**:
  - Stage 1: dropout = **0.09** (cao nhất — low-level features dễ overfit)
  - Stage 2: dropout = **0.06**
  - Stage 3: dropout = **0.03** (thấp nhất — high-level semantics cần giữ lại)
- Mục đích: tránh overfitting low-level features + tránh mất high-level semantics
- Đặc biệt quan trọng cho datasets nhỏ (EyeDiap)

> **Tại sao xen kẽ CNN ↔ Transformer?**
> - CNN trích xuất local features trước
> - Transformer fuse global context ngay sau đó
> - Lặp lại 3 lần ở 3 scales khác nhau → multi-scale global-local fusion

#### b) Module 5: Res_CBAM (Cải tiến từ CBAM)

Cải tiến từ CBAM (Convolutional Block Attention Module) với **residual connections**:

**Spatial Attention:**
$$M_s(F) = \sigma(f^{7 \times 7}(F))$$
- $f^{7 \times 7}$: convolution 7×7
- $\sigma$: sigmoid activation
- Focus vào **vùng quan trọng** trên ảnh (vùng mắt, periocular)

**Channel Attention:**
$$M_c(F) = \sigma(\text{MLP}(\text{AvgPool}(F)) + \text{MLP}(\text{MaxPool}(F)))$$
- Học tương quan giữa các channels
- Adaptive channel recalibration

**Res_CBAM tổng hợp:**
$$F_{out} = F_{in} + f_{DW}^{3 \times 3}(M_s(F) \otimes M_c(F) \otimes F_{in})$$
- $f_{DW}^{3 \times 3}$: **depthwise separable convolution** 3×3 (giữ lightweight)
- $\otimes$: element-wise multiplication
- **Residual connection**: $F_{in}$ cộng trực tiếp → tăng tốc convergence, tránh vanishing gradient

> **So sánh với CBAM gốc:** Res_CBAM thêm (1) residual connection, (2) depthwise separable conv → nhẹ hơn và hội tụ nhanh hơn

#### c) MLP Head (Regression Head)
- **2 Fully Connected layers** (thay vì 1 như thông thường)
- Hidden layer: **32 neurons**
- Output: **3D gaze direction vector**
- 2 layers tăng **nonlinear fitting ability** → phù hợp complex data distributions

### 3.3 Luồng dữ liệu qua mô hình

| Stage | Input Size | Output | Đặc điểm |
|---|---|---|---|
| **Stage 1** | 224×224 | Downsampled | Local + Global features (scale 1) |
| **Stage 2** | Smaller | More downsampled | Local + Global features (scale 2) |
| **Stage 3** | Smaller | 16× downsampled, C=112 | Local + Global features (scale 3) |
| **Dim Reduction** | C=112 | 32× downsampled, C=96 | Giảm kích thước trước final fusion |
| **Res_CBAM** | C=96 | C=96 (refined) | Channel + Spatial attention |
| **MLP** | Flattened | 3D vector | Gaze direction prediction |

## 4. Training Details — Đầy đủ

### 4.1 Cấu hình chung

| Parameter | Value |
|---|---|
| **Input size** | 224 × 224 × 3 (RGB) |
| **Output** | 3D gaze direction vector |
| **Loss function** | **L1 Loss** (Mean Absolute Error) |
| **Pre-training dataset** | ETH-XGaze |

### 4.2 Pre-training (ETH-XGaze)

| Parameter | Value |
|---|---|
| **Batch size** | 64 |
| **Epochs** | 30 |
| **Optimizer** | **AdamW** (betas = 0.88, 0.99) |
| **Learning rate** | **Cyclical Learning Rate (CLR)** |
| **CLR base_lr** | 0.0001 |
| **CLR max_lr** | 0.0005 |
| **CLR step size** | 5 |
| **Weight decay** | 0.5 |
| **Decay step** | 10 |
| **Warm-up** | 3 epochs (linear) |

> **Tại sao CLR?** Cyclical LR cho phép learning rate dao động trong khoảng, giúp thoát local optima và tăng generalization.

### 4.3 Fine-tuning (Per-dataset)

| Dataset | Batch Size | Epochs | LR | Weight Decay | Decay Step | Optimizer |
|---|---|---|---|---|---|---|
| **Gaze360** | 32 | 60 | 0.0005 | — | — | Adam (0.88, 0.999) |
| **MPIIFaceGaze** | 64 | 80 | 0.0005 | 0.5 | 60 | Adam (0.88, 0.999) |
| **EyeDiap** | 12 | 50 | 0.0005 | — | — | Adam (0.88, 0.999) |
| **RT-Gene** | 32 | 50 | 0.0005 | — | — | Adam (0.88, 0.999) |

- Tất cả datasets: **linear warm-up 5 epochs**
- EyeDiap dùng **linear decay dropout** (0.09, 0.06, 0.03) do dataset nhỏ → risk overfitting

### 4.4 Evaluation Protocol

| Dataset | Protocol |
|---|---|
| **MPIIFaceGaze** | Leave-one-out cross-validation (15-fold) |
| **EyeDiap** | 4-fold cross-validation |
| **RT-Gene** | 3-fold cross-validation |
| **Gaze360** | Standard train/test split |

### 4.5 Datasets sử dụng

| Dataset | Subjects | Môi trường | Đặc điểm |
|---|---|---|---|
| **ETH-XGaze** | 110 (47F, 63M) | Lab, SLR camera | 15 illuminations, high-res, pre-training |
| **Gaze360** | 238 | 5 indoor + 2 outdoor | Head pose & gaze rộng (360°) |
| **MPIIFaceGaze** | 15 | Everyday, ~45K images | In-the-wild, nhiều tháng |
| **EyeDiap** | 14 | Lab, ~16K images | Nhỏ, multi-condition |
| **RT-Gene** | 15 | Lab, ~92K images | Tương đối lớn |

## 5. Kết quả thực nghiệm — Đầy đủ

### 5.1 So sánh với Classical Methods (Table 2 trong paper)

| Method | Architecture | Params | FLOPs | MPIIFaceGaze | Gaze360 | EyeDiap | RT-Gene |
|---|---|---|---|---|---|---|---|
| [[It's Written All Over Your Face - Full-Face Appearance-Based Gaze Estimation\|Full-Face]] | CNN | — | — | 4.93° | — | 6.53° | — |
| CA-Net | CNN | — | — | 4.27° | — | 5.42° | — |
| Gaze360 (LSTM) | CNN+LSTM | — | — | — | 11.40° | — | — |
| PureGaze | CNN (ResNet-18) | — | — | 4.23° | — | 5.42° | — |
| [[L2CS-Net - Fine-Grained Gaze Estimation in Unconstrained Environments\|L2CS-Net]] | CNN (ResNet-50) | — | — | 3.92° | 10.41° | — | — |
| Self-Learning | CNN | — | — | 4.18° | 11.70° | 5.82° | 6.53° |
| EFE | CNN | — | — | 3.99° | — | — | — |
| [[Gaze Estimation using Transformer\|GazeTR]] | CNN+Transformer | 11.4M | 4.7G | 4.00° | 10.62° | 5.17° | 6.55° |
| GazeCaps | CNN+Capsule | 11.8M | 4.7G | 4.06° | **10.19°** | 5.44° | 6.92° |
| **FGI-Net** | **CNN+Swin Trans** | **1.5M** | **0.98G** | **3.74°** | 10.50° | **5.15°** | **6.02°** |

### 5.2 So sánh với Lightweight Methods (Table 3 trong paper)

| Method | Params | FLOPs | MPIIFaceGaze | EyeDiap |
|---|---|---|---|---|
| Dilated-Net | 4.5M | — | 4.42° | 5.72° |
| LeViT-128S | 3.96M | 0.36G | 5.01° | 5.85° |
| T2T-ViT-7 | 4.08M | 1.07G | 4.65° | 5.90° |
| **FGI-Net** | **1.5M** | **0.98G** | **3.74°** | **5.15°** |

> FGI-Net giảm ít nhất **61.5% params** so với các lightweight models khác

### 5.3 Efficiency Comparison

| So sánh | Params giảm | FLOPs giảm |
|---|---|---|
| FGI-Net vs GazeCaps | **87.1%** | **79.1%** |
| FGI-Net vs GazeTR | **86.7%** | **79.2%** |
| FGI-Net vs Dilated-Net | **66.7%** | — |

### 5.4 Convergence Speed (So sánh tốc độ hội tụ)

| So sánh | Gaze360 | EyeDiap |
|---|---|---|
| FGI-Net vs GazeTR | **25% ít iterations hơn** | **37.5% ít iterations hơn** |
| FGI-Net vs ResNet-18 | Tương đương (large data), tốt hơn (small data) | Tốt hơn |
| FGI-Net vs Swin Transformer | Tốt hơn nhiều | Tốt hơn |

**Phân tích convergence:**
- Trên **datasets nhỏ** (EyeDiap): FGI-Net hội tụ nhanh hơn rõ rệt + ít fluctuation
- Trên **datasets lớn** (RT-Gene): ResNet-18 gần bằng FGI-Net về convergence
- Trên **Gaze360**: FGI-Net không vượt trội ở 20 epochs đầu nhưng **ổn định hơn** (ít fluctuation)

### 5.5 Ablation Study (Table 5 trong paper)

| Configuration | MPIIFaceGaze | Gaze360 | EyeDiap | RT-Gene |
|---|---|---|---|---|
| **FGI-Net (full)** | **3.74°** | **10.50°** | **5.15°** | **6.02°** |
| w/o Residual connections | Tăng nhẹ | Tăng nhiều | Tăng | Tăng nhẹ |
| w/o Res_CBAM | Tăng nhẹ | Tăng nhiều | Tăng | Tăng nhẹ |

**Phân tích ablation:**
- **Gaze360 bị ảnh hưởng nhiều nhất** khi bỏ components → dataset có nhiều subjects nhưng ít samples/person, head pose + gaze rộng
- **MPIIFaceGaze và RT-Gene ít bị ảnh hưởng** → nhiều samples/person hơn, head pose + gaze hẹp hơn
- **Residual connections** quan trọng cho convergence và gradient flow
- **Res_CBAM** quan trọng cho attention vào vùng mắt

## 6. Đóng góp chính (Key Contributions)

1. **Global Information Fusion Module (GIFM):** Module xen kẽ CNN + Swin Transformer, expand receptive field qua shift window mechanism, không cần stack conv/pooling
2. **Linear Decay Dropout:** Dropout giảm dần (0.09 → 0.06 → 0.03) qua 3 stages, chống overfitting low-level features + giữ high-level semantics
3. **Res_CBAM:** Cải tiến CBAM với residual connections + depthwise separable conv → lightweight attention module
4. **Extreme Lightweight:** Chỉ **1.5M params** và **0.98G FLOPs** — giảm 87% params so với GazeCaps
5. **Fast Convergence:** Hội tụ nhanh hơn CNN, Transformer, và CNN+Transformer models
6. **Competitive Accuracy:** Đạt kết quả tốt nhất hoặc cạnh tranh trên 4 benchmark datasets

## 7. So sánh tổng hợp với các papers khác trong vault

| Tiêu chí | Full-Face (2017) | GazeTR (2022) | L2CS-Net (2022) | **FGI-Net (2024)** |
|---|---|---|---|---|
| **Backbone** | CNN 5-6 layers | ResNet-18 | ResNet-50 | **EfficientNet + Swin Trans** |
| **Global Info** | Spatial weights | Self-attention | Không có | **GIFM (shift window)** |
| **Attention** | Spatial weights | Multi-head self-attn | Không có | **Res_CBAM** |
| **Params** | — | 11.4M | ~25M | **1.5M** |
| **FLOPs** | — | 4.7G | — | **0.98G** |
| **Loss** | L1/L2 | L2 (MSE) | CE + β·MSE | **L1 Loss** |
| **Prediction** | Direct regression | Direct regression | Cls + Soft Reg | **Direct regression (3D vector)** |
| **MPIIFaceGaze** | 4.93° | 4.00° | 3.92° | **3.74°** |
| **EyeDiap** | 6.53° | 5.17° | — | **5.15°** |
| **Gaze360** | — | 10.62° | 10.41° | 10.50° |
| **RT-Gene** | — | 6.55° | — | **6.02°** |
| **Deploy target** | Server | Server | Server | **Mobile/Edge** |

## 8. Hạn chế & Hướng phát triển

### Hạn chế
- Gaze360 chưa đạt best (10.50° vs GazeCaps 10.19°) — do dataset có head pose/gaze rất rộng, ít samples/person
- Swin Transformer component trên Gaze360 performance kém → dataset characteristics ảnh hưởng
- Chưa có code public (tại thời điểm preprint)
- Paper là preprint (arXiv), chưa peer-reviewed tại conference/journal

### Hướng phát triển (từ paper)
- Tích hợp thêm **Capsule Network** để preserve positional relationships giữa features (output vector thay vì scalar)
- Tận dụng CNN feature extraction + Transformer receptive field + Capsule information preservation
- Triển khai trên **mobile devices** và **embedded systems**

## 9. Connections

- **So sánh với:** [[It's Written All Over Your Face - Full-Face Appearance-Based Gaze Estimation]], [[Gaze Estimation using Transformer]], [[L2CS-Net - Fine-Grained Gaze Estimation in Unconstrained Environments]], [[iTracker]]
- **Backbone:** [[CNN Architecture]], EfficientNet, Swin Transformer
- **Attention:** [[Attention Mechanism]], CBAM
- **Concept:** [[Appearance-Based Gaze Estimation]]
- **Datasets:** [[MPIIGaze]], [[EYEDIAP]], ETH-XGaze, Gaze360, RT-Gene
- **Related architectures:** MobileNetV2, MobileViT, ShuffleNet, SqueezeNet

## 10. Takeaways cho nghiên cứu

> **Bài học 1:** Xen kẽ CNN ↔ Transformer ở nhiều scales là cách hiệu quả để có cả local + global features mà vẫn lightweight

> **Bài học 2:** Linear decay dropout (cao → thấp) qua các stages giúp cân bằng overfitting/underfitting ở từng level features

> **Bài học 3:** EfficientNet composite scaling (depth + width + resolution) vẫn là nền tảng tốt cho lightweight design

> **Bài học 4:** Res_CBAM (CBAM + residual + depthwise sep conv) là attention module nhẹ nhưng hiệu quả

> **Bài học 5:** 1.5M params có thể đạt accuracy tương đương hoặc tốt hơn 11-25M params models — architecture design quan trọng hơn model size

## 11. Trích dẫn (Citation)

```bibtex
@article{cheng2024lightweight,
  title={Lightweight Gaze Estimation Model Via Fusion Global Information},
  author={Cheng, Zhang and Wang, Yanxia},
  journal={arXiv preprint arXiv:2411.18064},
  year={2024}
}
```

## Liên quan
- [[ERCF — Fusion, gaze head, hàm mất mát và metric]]
- [[ERCF Method Paper (Full Specification)]]
- [[FGI-Net (Lightweight Gaze Estimation Model)]]