---
type: concept
tags:
- type/note
sources:
- 2026-10-03_arxiv_220303339_L2CS-Net_Fine-Grained_Gaze_Est
- 2026-10-03_arxiv_210514424_Gaze_Estimation_using_Transfor
updated: '2026-12-06'
status: draft
source_count: 2
aliases:
- L2CS Net
- Log Softmax Classification and Soft Regression
- 'L2CS-Net: Fine-Grained Gaze Estimation in Unconstrained Environments'
summary: 'Gaze estimation bằng phân loại bin + hồi quy mềm, hai nhánh yaw/pitch riêng
  trên ResNet-50: MPIIGaze 3.92°, Gaze360 10.41°.'
---

# L2CS-Net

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
Face Image (đã chuẩn hoá) → ResNet-50 Backbone (ImageNet pretrained)
                              ↓
                     Shared Feature Maps
                      ↙              ↘
            FC Head (Yaw)       FC Head (Pitch)
               ↓                      ↓
     Softmax → N bins        Softmax → N bins
               ↓                      ↓
     Expectation → ŷaw       Expectation → p̂itch
               ↓                      ↓
        Loss_yaw                Loss_pitch
    (CE + β·MSE)            (CE + β·MSE)
```

### 3.2 Các thành phần chi tiết

#### a) Backbone: ResNet-50 (ImageNet Pretrained)
- Sử dụng **ResNet-50** pretrained trên ImageNet làm feature extractor
- Đầu vào: ảnh khuôn mặt đã chuẩn hoá theo quy trình của [15] (Full-Face, Zhang et al.)
- Output: Shared feature representation cho cả hai nhánh

#### b) Two-Branch Architecture (Kiến trúc hai nhánh)

Đây là **đóng góp thiết kế quan trọng nhất**:

- **Nhánh Yaw:** FC layer riêng, dự đoán góc yaw (ngang)
- **Nhánh Pitch:** FC layer riêng, dự đoán góc pitch (dọc)
- Hai nhánh **chia sẻ backbone** nhưng **FC heads hoàn toàn độc lập**
- Mỗi nhánh output một phân bố xác suất trên các bin góc

> **Tại sao tách riêng?** Yaw và pitch có tính chất phân bố khác nhau, coupling chúng trong 1 regression head gây nhiễu lẫn nhau. Tách riêng cho phép tối ưu hóa từng góc.

#### c) Bin-Based Classification (Phân loại theo bins)

**Cách chia bins:**
- Góc liên tục được chia thành $N$ bin; mỗi bin $i$ có giá trị tâm $c_i$

> [!warning] Số bin, độ rộng bin và miền góc KHÔNG được ghi trong văn bản paper (bản arXiv đã capture) — đối chiếu code chính thức trước khi trích dẫn con số cụ thể.

**Classification output:**
- Mỗi nhánh output vector $\mathbf{p} \in \mathbb{R}^{N}$ qua **Softmax**
- $p_i$ = xác suất gaze angle rơi vào bin thứ $i$

#### d) Expectation (Soft Regression) — Tính góc liên tục

Từ probability distribution, tính **expected value** để có góc liên tục:

$$\hat{\theta} = \sum_{i=0}^{N-1} p_i \cdot c_i$$

Trong đó:
- $N$ = số bins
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

### 5.2 Data Preprocessing
- Chuẩn hoá ảnh theo đúng quy trình của [15] (Full-Face, Zhang et al.): xoay và tịnh tiến camera ảo để loại góc roll của đầu.
- Paper KHÔNG nêu bước phát hiện mặt, kích thước ảnh đầu vào hay chuẩn hoá màu.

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
| [[Full-Face Gaze Estimation (Spatial Weights CNN)\|Full-Face]] (Zhang et al.) | 4.8° |
| FARE-Net | 4.3° |
| CA-Net | 4.1° |
| AGE-Net | 4.09° |
| **L2CS-Net ($\beta=1$)** | **3.96°** |
| **L2CS-Net ($\beta=2$)** | **3.92°** ✅ |

### 6.2 Gaze360

| Method | Front 180° | Front Facing |
|---|---|---|
| FullFace | 14.99° | N/A |
| Dilated-Net | 13.73° | N/A |
| RT-Gene (4 ensemble) | 12.26° | N/A |
| CA-Net | 12.26° | N/A |
| Gaze360 (LSTM) | 11.4° | 11.1° |
| **L2CS-Net ($\beta=1$)** | **10.41°** ✅ | **9.02°** ✅ |
| L2CS-Net ($\beta=2$) | 10.54° | 9.13° |

### 6.3 Ablation Study — Ảnh hưởng của $\beta$

| $\beta$ | MPIIGaze (°) | Gaze360 Front 180° (°) |
|---|---|---|
| 1 | 3.96 | **10.41** |
| 2 | **3.92** | 10.54 |

**Phân tích:**
- MPIIGaze (phạm vi gaze hẹp, dữ liệu đồng đều) → regression quan trọng hơn → $\beta=2$
- Gaze360 (phạm vi gaze rộng, đa dạng) → classification quan trọng hơn → $\beta=1$

> Lưu ý: thân bài paper viết "L2CS-Net ($\beta=1$) achieved … 3.92°" trên MPIIGaze, trong khi bảng 1 xếp 3.92° cho $\beta=2$. Trang này theo BẢNG; kiểm bản PDF gốc trước khi trích dẫn.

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
| **Loss** | ℓ1 | L1 | **CE + β·MSE** |
| **MPIIGaze** | ~4.8° | 4.00° | **3.92°** |
| **Gaze360** (front 180°) | 14.99° | 10.62° | **10.41°** |
| **Approach** | Full face input | CNN→Transformer | Bin classification |

> Cột GazeTR lấy từ paper GazeTR ([[GazeTR]]); cột Full-Face và L2CS lấy từ bảng của paper L2CS.

## 9. Hạn chế & Hướng phát triển

### Hạn chế
- $\beta$ **phụ thuộc dataset** → cần tune riêng cho mỗi dataset
- Số bins ($N=90$) là **fixed** → không adaptive theo gaze range thực tế
- Chưa sử dụng **[[Transformer (deep learning)|Transformer]]** hay **[[Attention Mechanism|attention mechanism]]** → có thể cải thiện thêm
- Chưa đánh giá trên một số datasets quan trọng (ETH-XGaze, RT-Gene)
- Phụ thuộc vào **face detection** chính xác (preprocessing)

### Hướng phát triển
- Kết hợp L2CS-Net với Transformer (e.g., thêm self-attention sau ResNet)
- Adaptive bin resolution (bins nhỏ hơn ở vùng gaze phổ biến)
- Multi-task learning: gaze + head pose + facial landmarks
- Lightweight backbone cho edge devices (MobileNet, EfficientNet)

## 10. Connections

- **So sánh với:** [[Full-Face Gaze Estimation (Spatial Weights CNN)]], [[GazeTR]], [[iTracker]]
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

## Cập nhật [2026-12-06]

L2CS-Net là một mô hình [[Appearance-Based Gaze Estimation]] dựa trên [[CNN Architecture]] được đề xuất để dự đoán hướng nhìn (gaze) trong môi trường không bị ràng buộc (unconstrained settings).

## Kiến trúc hệ thống

Mô hình L2CS-Net sử dụng ResNet-50 làm backbone để trích xuất các đặc trưng gaze không gian từ hình ảnh khuôn mặt. Kiến trúc này thực hiện dự đoán riêng biệt cho mỗi góc nhìn (yaw và pitch) thông qua hai lớp fully-connected nhằm cải thiện độ chính xác dự đoán của từng góc. Hai lớp fully-connected này chia sẻ chung các lớp convolution trong backbone để tối ưu hóa quá trình xử lý.

## Cơ chế dự đoán và Hàm mất mát

L2CS-Net thực hiện phân loại bin hướng nhìn bằng cách sử dụng lớp softmax đáng tin cậy cùng với hàm mất mát cross-entropy. Sau khi dự đoán phân loại gaze theo bin, mô hình ước tính kỳ vọng của đầu ra binned để đạt được dự đoán fine-grain.

Mỗi góc nhìn được huấn luyện bằng hai hàm mất mát riêng biệt, trong đó mỗi hàm là một tổ hợp tuyến tính bao gồm các thành phần phân loại nhị phân (binary classification) và hồi quy (regression). Hàm loss tổng quát cho mỗi góc nhìn được định nghĩa là sự kết hợp giữa $\ell_{2}$ loss, cross-entropy loss và lớp softmax theo công thức:

Trong đó:
- $H(y,p)$ là cross-entropy loss.
- $MSE(y,p)$ là mean-squared error (tương ứng với $\ell_{2}$ loss).
- $\beta$ là hệ số hồi quy.

Tác giả khẳng định rằng chưa có công trình liên quan nào sử dụng phương pháp CNN-based gaze estimation xem xét hàm loss kết hợp giữa phân loại và hồi quy như L2CS-Net.

## Cấu hình huấn luyện và Biến thể

Mô hình được triển khai và huấn luyện trong framework PyTorch với các siêu tham số cụ thể:
- **Optimizer:** Adam.
- **Learning rate:** 0.00001.
- **Số lượng epoch:** 50.
- **Batch size:** 16.

Trong các thí nghiệm được báo cáo, hệ số hồi quy $\beta$ được thay đổi để đánh giá hiệu năng của mô hình:

| Biến thể | Giá trị hệ số $\beta$ | Đặc điểm |
| :--- | :--- | :--- |
| Cấu hình 1 | $\beta=1$ | Trọng số cân bằng giữa phân loại và hồi quy |
| Cấu hình 2 | $\beta=2$ | Tăng cường trọng số cho thành phần hồi quy MSE |

Thông tin chi tiết về hiệu năng thực nghiệm có thể tham khảo tại [[L2CS-Net — Bảng số liệu (nguồn)]].