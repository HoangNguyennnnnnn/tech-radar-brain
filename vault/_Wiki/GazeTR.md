---
type: concept
tags:
- type/note
sources:
- 2026-10-03_arxiv_210514424_Gaze_Estimation_using_Transfor
updated: '2026-12-06'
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
| **Aliases** | Gaze Transformer, GazeTR-Model |

## 1. Tổng quan (Abstract)

Bài báo **đánh giá một cách có hệ thống** hiệu quả của [[Transformer (deep learning)|kiến trúc Transformer]] trong bài toán gaze estimation. GazeTR là một kiến trúc mô hình tiên phong trong lĩnh vực [[Appearance-Based Gaze Estimation]], khai thác sức mạnh của [[Kiến trúc Transformer và Biểu diễn Token]] để tối ưu hóa độ chính xác của hướng nhìn. Hai kiến trúc được khảo sát:

1. **GazeTR-Pure:** Vision Transformer (ViT) thuần túy, thiết kế dựa trên nền tảng ViT-Base.
2. **GazeTR-Hybrid:** Kết hợp CNN + Transformer.

**Kết quả chính:** GazeTR-Hybrid **vượt trội đáng kể** so với GazeTR-Pure trên tất cả benchmark, đạt SOTA với ít parameters hơn. Sự kết hợp giữa khả năng trích xuất đặc trưng cục bộ (CNN) và thiết lập mối quan hệ toàn cục (Transformer) giúp mô hình vượt qua các giới hạn của kiến trúc CNN truyền thống.

## 2. Motivation & Vấn đề

### 2.1 Bối cảnh
- Transformer đã chứng minh hiệu quả trong nhiều bài toán [[Thị giác Máy tính|computer vision]] (ViT, DETR, Swin Transformer...)
- Tuy nhiên, **chưa có nghiên cứu hệ thống** đánh giá Transformer cho gaze estimation.
- Câu hỏi: Transformer có thể thay thế hoặc bổ sung CNN trong gaze estimation không?

### 2.2 Hạn chế của phương pháp hiện tại
- **CNN-only methods** (e.g., [[Full-Face Gaze Estimation (Spatial Weights CNN)]]):
  - Tốt ở trích xuất **local features** (cạnh, texture, chi tiết mắt).
  - Hạn chế trong việc nắm bắt **long-range dependencies** giữa các vùng xa nhau trên khuôn mặt.
  - Receptive field tăng chậm qua các layers.
- **Pure Transformer:**
  - Tốt ở **global context** nhưng thiếu inductive bias của convolution.
  - Cần rất nhiều dữ liệu (data-hungry) và tốn parameters.

### 2.3 Insight chính
- **Kết hợp tốt nhất cả hai thế giới:** CNN cho local features + Transformer cho global relationships.
- Self-attention giúp mô hình học được mối quan hệ giữa các vùng mặt xa nhau (e.g., mắt trái ↔ mắt phải, mắt ↔ hướng đầu).

## 3. Kiến trúc mô hình (Architecture)

### 3.1 GazeTR-Pure (Pure Vision Transformer)

GazeTR-Pure được xây dựng dựa trên [[Kiến trúc Transformer và Biểu diễn Token]] với thiết kế kế thừa từ ViT-Base. Quá trình xử lý hình ảnh đầu vào được thực hiện qua các bước:

1. **Phân mảnh hình ảnh (Patch Partitioning)**: Ảnh khuôn mặt $\boldsymbol{I}\in\mathbb{R}^{H\times W\times C}$ được chia thành các patch kích thước $P\times P$. Cụ thể, mô hình chia ảnh thành $14\times 14$ patches với độ phân giải mỗi patch là $16\times 16$.
2. **Ánh xạ tuyến tính (Linear Projection)**: Sử dụng một MLP để chiếu các patch vào không gian đặc trưng $D=768$ chiều. Công thức ánh xạ tuyến tính $T$ là:
\[T:\mathbb{R}^{\frac{HWC}{P^{2}}}\rightarrow\mathbb{R}^{D}\]
Kết quả tạo ra ma trận đặc trưng hình ảnh $\boldsymbol{z_{img}}\in\mathbb{R}^{P^{2}\times D}$.
3. **Cấu trúc Token và Embedding**: Một token học được $\boldsymbol{z_{token}}\in\mathbb{R}^{1\times D}$ và position embedding $\boldsymbol{z_{pos}}\in\mathbb{R}^{(1+P^{2})\times D}$ được tích hợp để tạo thành ma trận đầu vào cuối cùng $\boldsymbol{z}$:
\[\boldsymbol{z}=[\boldsymbol{z_{token}};\boldsymbol{z_{img}}]+\boldsymbol{z_{pos}}\]
4. **Transformer Encoder**: Sử dụng 12 lớp Transformer. Các siêu tham số bao gồm:
    - **MSA (Multi-Head Self-Attention)**: 64 heads.
    - **MLP Block**: Kích thước ẩn 4096.
    - **Regularization**: Dropout tỉ lệ 0.1 sau mỗi lớp MLP.
5. **Gaze Regression Head**: Biểu diễn ánh nhìn được trích xuất từ vector đặc trưng đầu tiên (vị trí của $\boldsymbol{z_{token}}$). Kết quả ánh nhìn $\boldsymbol{\rm{g}}$ được tính toán qua bộ hồi quy MLP:
\[\boldsymbol{\rm{g}}=\rm{MLP}(Transformer(\boldsymbol{z})[0,:])\]

### 3.2 GazeTR-Hybrid (CNN + Transformer) ⭐

Đây là kiến trúc chính và đóng góp cốt lõi:

```
Face Image (224×224) → ResNet-18 Backbone → Feature Map (7×7×512) → 1×1 Conv (7×7×32) → Flatten (7×7 token × 32 chiều) → Transformer Encoder (6 layers) → FC Layer → Gaze Direction (yaw, pitch)
```

#### a) CNN Backbone (ResNet-18)
- Trích xuất **local spatial features** từ ảnh khuôn mặt. Output: Feature map **7×7×512**.
- Thêm **1×1 convolutional layer** để giảm channels: 512 → 32. Kết quả: Feature map **7×7×32**.

#### b) Token Embedding
- Feature map 7×7×32 được **flatten** thành **7×7 token** (mỗi token 32 chiều).
- Mỗi token tương ứng với một vùng spatial trên khuôn mặt. Thêm **positional encoding** để giữ thông tin vị trí.

#### c) Transformer Encoder
- **6 layers** transformer encoder với **8-head self-attention**.
- **MLP hidden size:** 512. Self-attention cho phép mỗi token attend đến tất cả tokens khác để capture **long-range dependencies**.

#### d) Gaze Regression Head
- Output của transformer đi qua **FC layer** để dự đoán **gaze direction** (yaw, pitch).

### 3.3 So sánh kiến trúc

| Thành phần | GazeTR-Pure | GazeTR-Hybrid |
|---|---|---|
| **Feature Extraction** | Patch + Linear Projection | ResNet-18 CNN |
| **Global Modeling** | Transformer Encoder (12 layers) | Transformer Encoder (6 layers) |
| **Parameters** | ~104M | **~11.4M** |
| **Local Features** | Yếu (không có conv) | Mạnh (ResNet-18) |
| **Global Context** | Có | Có |
| **Performance** | Kém nhất | **Tốt nhất** |

## 4. Training Details

### 4.1 Loss Function
- **L1-loss**: Minimize angular error giữa predicted và ground truth gaze direction (yaw, pitch).

### 4.2 Pre-training Strategy
Một đóng góp quan trọng là đề xuất pre-training strategy chuyên biệt. Thay vì chỉ sử dụng phương pháp khởi tạo trọng số thông thường từ [[ImageNet Benchmark and Datasets]], bài báo thực hiện pre-training trên các bộ dữ liệu gaze quy mô lớn (như **ETH-XGaze**). Chiến lược này giúp mô hình học được các biểu diễn không gian và đặc trưng mắt phù hợp hơn, cải thiện đáng kể kết quả khi fine-tuning trên các target datasets (MPIIGaze, Gaze360, v.v.).

| Thành phần | Phương pháp truyền thống | Chiến lược GazeTR |
| :--- | :--- | :--- |
| **Kiến trúc tiêu biểu** | CNN truyền thống | Hybrid transformers |
| **Nguồn dữ liệu Pre-training** | [[ImageNet Benchmark and Datasets]] | Các bộ dữ liệu gaze quy mô lớn |
| **Hiệu suất đạt được** | Tiêu chuẩn | State-of-the-art (SOTA) trên 4 bộ dữ liệu |
| **Khả năng hội tụ** | Phụ thuộc vào domain tổng quát | Tối ưu hóa cho đặc trưng hướng nhìn |

### 4.3 Evaluation
- **Metric:** Mean Angular Error (°) — càng thấp càng tốt.
- Cross-dataset evaluation để đánh giá generalization.

## 5. Kết quả thực nghiệm

### 5.1 Benchmark Comparison

| Method | Params | MPIIFaceGaze | Gaze360 | EyeDiap | RT-Gene |
|---|---|---|---|---|---|
| **GazeTR-Hybrid** | **11.4M** | **4.00°** | **10.62°** | **5.17°** | **6.55°** |
| GazeTR-Conv (CNN only) | 11.2M | 4.21° | 11.09° | 5.35° | 6.95° |
| ResNet-50 | 25.5M | 4.11° | 10.73° | 5.27° | 6.54° |
| **GazeTR-Pure** | ~104M | 4.74° | 13.58° | 5.72° | 8.06° |

### 5.2 Phân tích kết quả

1. **Hybrid >> Pure Transformer:** GazeTR-Hybrid tốt hơn Pure trên **tất cả** datasets. Pure transformer thiếu local feature extraction và không đạt kết quả cạnh tranh dù lượng tham số lớn.
2. **Hybrid > CNN-only:** GazeTR-Hybrid tốt hơn cả ResNet-50 lẫn GazeTR-Conv, chứng minh Transformer bổ sung khả năng **global context** hiệu quả.
3. **Parameter Efficiency:** Hybrid đạt SOTA với chỉ 11.4M params so với 104M của Pure.
4. **Self-Attention Analysis:** Visualization cho thấy các tokens ở vùng mắt attend mạnh đến nhau và các vùng facial khác, tạo ra consistent gaze representation.

### 5.3 Ảnh hưởng của Pre-training
- Pre-training trên ETH-XGaze giúp cải thiện đáng kể performance, đặc biệt quan trọng cho Transformer để học attention patterns từ dữ liệu lớn.

## 6. Đóng góp chính (Key Contributions)

1. **Systematic Assessment:** Đánh giá có hệ thống đầu tiên về Transformer trong gaze estimation.
2. **GazeTR-Pure vs GazeTR-Hybrid:** So sánh hai paradigm và chứng minh hybrid là tối ưu.
3. **State-of-the-art:** Đạt SOTA trên nhiều benchmarks thuộc nhóm [[Gaze Estimation Datasets]].
4. **Self-attention analysis:** Phân tích cách self-attention hoạt động trong gaze estimation.
5. **Open-source:** Release code và pre-trained models.

## 7. So sánh với Full-Face Method

| Tiêu chí | Full-Face (Zhang et al. 2017) | GazeTR-Hybrid (2022) |
|---|---|---|
| **Backbone** | CNN (5-6 layers) | ResNet-18 + Transformer |
| **Attention** | Spatial weights (learned weight map) | Self-attention (multi-head) |
| **Global Context** | Hạn chế | Mạnh (Transformer) |
| **Approach** | Suppress/enhance spatial regions | Token-level attention across regions |
| **Era** | Pre-Transformer (2017) | Transformer era (2022) |

## 8. Hạn chế & Hướng phát triển

### Hạn chế
- Vẫn cần pre-training trên large-scale dataset để đạt performance tốt.
- Pure Transformer performance kém → chưa tận dụng hết tiềm năng của kiến trúc thuần attention.
- Chưa khám phá các Transformer variants mới (Swin, DeiT, etc.) trong bài báo gốc.

### Hướng phát triển (đã xuất hiện sau 2022)
- **TGGNet (2026):** Transformer + Graph Neural Network cho facial landmarks.
- **ARGaze (2026):** Autoregressive Transformer cho egocentric gaze.
- **Gaze-LLE (2024):** Frozen foundation models (DINOv2) + lightweight decoder.
- Tích hợp với larger foundation models (CLIP, DINOv2, MAE).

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
- [[Appearance-Based Gaze Estimation — Bảng số liệu (nguồn)]]
- [[GazeTR — Bảng số liệu (nguồn)]]
- [[FGI-Net (Lightweight Gaze Estimation Model)]]
- [[GazeTR Training & Evaluation]]
- [[GazeTR Benchmarks]]

## Cập nhật [2026-12-06]

GazeTR-Hybrid sử dụng [[CNN Architecture]] (cụ thể là các lớp tích chập của ResNet-18) để trích xuất đặc trưng cục bộ từ ảnh khuôn mặt. Quá trình này tạo ra các feature maps $\boldsymbol{f_{img}}\in\mathbb{R}^{h\times w\times c}$ với kích thước cụ thể là $7\times 7\times 512$. Sau đó, mô hình sử dụng thêm một lớp tích chập $1\times 1$ để điều chỉnh kênh, thu được bản đồ đặc trưng $7\times 7\times 32$ trước khi đưa vào transformer.

Để chuẩn bị dữ liệu cho transformer, feature maps được reshape thành ma trận $\boldsymbol{f_{p}}\in\mathbb{R}^{l\times c}$ với $l=h\cdot w$. Mô hình thực hiện các bước bổ sung sau:
- Thêm token $\boldsymbol{f_{token}}\in\mathbb{R}^{1\times c}$ vào ma trận đặc trưng.
- Thêm position embedding $\boldsymbol{f_{pos}}\in\mathbb{R}^{(l+1)\times c}$ vào ma trận trước khi đưa vào transformer.
- Sử dụng transformer kết hợp với MLP để hồi quy ánh nhìn.

GazeTR-Hybrid được đánh giá dựa trên ba siêu tham số chính: số lớp transformer ($L$), số đầu multi-head self-attention ($N$) và chiều đầu vào của transformer ($D$).

### Ảnh hưởng của số lớp ($L$)
Hiệu suất của mô hình có xu hướng giảm khi $L$ tăng lên 12, sau đó cải thiện nhẹ khi tiếp tục tăng số lớp. Mô hình 36 lớp vượt trội hơn mô hình 6 lớp trên tập dữ liệu MPIIFaceGaze và RT-Gene nhưng lại cho kết quả kém hơn trên [[EYEDIAP]] và Gaze360.

| Số lớp ($L$) | MPIIFaceGaze | [[EYEDIAP]] | Gaze360 | RT-Gene |
| :--- | :--- | :--- | :--- | :--- |
| $L=6$ | $4.00^{\circ}$ | $5.17^{\circ}$ | $10.62^{\circ}$ | $6.55^{\circ}$ |
| $L=12$ | $3.99^{\circ}$ | $5.29^{\circ}$ | $10.82^{\circ}$ | $6.84^{\circ}$ |
| $L=24$ | $3.96^{\circ}$ | $5.31^{\circ}$ | $10.73^{\circ}$ | $6.64^{\circ}$ |
| $L=36$ | $3.97^{\circ}$ | $5.28^{\circ}$ | $10.64^{\circ}$ | $6.53^{\circ}$ |

### Ảnh hưởng của số đầu ($N$) và chiều đầu vào ($D$)
Thực nghiệm cho thấy việc tăng số lượng đầu $N$ không mang lại sự cải thiện rõ rệt về hiệu suất. Biến thể $N=4$ đạt kết quả tốt nhất trên MPIIFaceGaze và Gaze360. Đối với chiều đầu vào $D$, việc tăng lên 512 làm suy giảm hiệu suất mô hình.

| Tham số | Biến thể | MPIIFaceGaze | [[EYEDIAP]] | Gaze360 | RT-Gene |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Heads ($N$)** | $N=1$ | $4.04^{\circ}$ | $5.09^{\circ}$ | $10.64^{\circ}$ | $6.86^{\circ}$ |
| | $N=4$ | $3.88^{\circ}$ | $5.28^{\circ}$ | $10.56^{\circ}$ | $6.57^{\circ}$ |
| | $N=8$ | $4.00^{\circ}$ | $5.17^{\circ}$ | $10.62^{\circ}$ | $6.55^{\circ}$ |
| | $N=16$ | $3.90^{\circ}$ | $5.30^{\circ}$ | $10.69^{\circ}$ | $6.74^{\circ}$ |
| **Dim ($D$)** | $D=32$ | $4.00^{\circ}$ | $5.17^{\circ}$ | $10.62^{\circ}$ | $6.55^{\circ}$ |
| | $D=256$ | $3.93^{\circ}$ | $5.25^{\circ}$ | $10.59^{\circ}$ | $6.57^{\circ}$ |
| | $D=512$ | $4.07^{\circ}$ | $5.42^{\circ}$ | $11.20^{\circ}$ | $6.73^{\circ}$ |

## Biến thể GazeTR-Hybrid (POG)

Biến thể POG (Point of Gaze) được sửa đổi bằng cách tích hợp thêm thông tin vị trí góc mắt và góc mặt vào lớp MLP cuối cùng để tăng độ chính xác. Kết quả đạt được trên các [[Gaze Estimation Datasets]] như sau:
- **MPIIFaceGaze**: POG đạt $3.6$ cm và Gaze Direction đạt $3.08^{\circ}$.
- **[[EYEDIAP]]**: POG đạt $7.81$ cm và Gaze Direction đạt $5.52^{\circ}$.

## Nghiên cứu triệt tiêu (Ablation Study)

Trong các thử nghiệm triệt tiêu, việc loại bỏ self-attention được thực hiện bằng cách cố định trọng số chú ý thành trọng số trung bình. Kết quả cho thấy self-attention đóng vai trò quan trọng, với sự cải thiện lớn nhất lên tới $0.99^{\circ}$ trên tập Gaze360 ở cấu hình $L=36$.

| Cấu hình | MPIIFaceGaze | [[EYEDIAP]] | Gaze360 | RT-Gene |
| :--- | :--- | :--- | :--- | :--- |
| $L=6$ Hybrid | $4.00^{\circ}$ | $5.17^{\circ}$ | $10.62^{\circ}$ | $6.55^{\circ}$ |
| w/o self-attention | $4.19^{\circ}$ | $5.43^{\circ}$ | $10.96^{\circ}$ | $6.56^{\circ}$ |
| w/o deep convolution* | $4.45^{\circ}$ | $5.50^{\circ}$ | $12.38^{\circ}$ | $7.51^{\circ}$ |
| $L=36$ Hybrid | $3.97^{\circ}$ | $5.28^{\circ}$ | $10.64^{\circ}$ | $6.53^{\circ}$ |
| w/o self-attention | $4.01^{\circ}$ | $5.67^{\circ}$ | $11.53^{\circ}$ | $7.32^{\circ}$ |
| w/o deep convolution* | $4.57^{\circ}$ | $5.38^{\circ}$ | $12.51^{\circ}$ | $7.95^{\circ}$ |

GazeTR-Hybrid sở hữu $11.4$ M tham số, trong đó thành phần transformer chỉ tiêu tốn thêm $0.2$ M tham số so với [[GazeTR-Conv]]. Mô hình đạt hiệu suất cao hơn ResNet-50 trong khi chỉ sử dụng ít hơn một nửa số lượng tham số.

Về quy trình [[GazeTR Training & Evaluation]], pre-training đóng vai trò quyết định: khi không có pre-training, GazeTR-Hybrid kém hơn [[GazeTR-Conv]] ở ba bộ dữ liệu, nhưng khi có pre-training, nó vượt trội hơn trên mọi bộ dữ liệu. Ngoài ra, cơ chế self-attention giúp cải thiện hiệu suất đặc biệt hiệu quả ở các vùng ngoài của góc đầu (head pose), trong khi các vùng trung tâm chỉ có cải thiện tương đối nhỏ (hiệu suất được tính bằng cách cụm mẫu theo head pose thành các vùng địa phương $1^{\circ}\times 1^{\circ}$).