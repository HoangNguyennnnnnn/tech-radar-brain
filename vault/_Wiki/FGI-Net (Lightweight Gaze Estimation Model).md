---
type: concept
aliases:
- FGI-Net
- Fusion Global Information Network
summary: 'Mô hình gaze estimation nhẹ 1.51M tham số / 0.38G FLOPs: CNN (EfficientNet)
  xen kẽ shifting window (Swin) + Res_CBAM; MPIIFaceGaze 3.74°.'
tags:
- type/concept
sources:
- 2026-10-03_arxiv_241118064_Lightweight_Gaze_Estimation_Mo
updated: '2026-12-06'
status: draft
source_count: 1
---

# FGI-Net (Lightweight Gaze Estimation Model)

**FGI-Net** (Fusion Global Information Network) là mô hình ước lượng hướng nhìn **nhẹ** từ ảnh khuôn mặt, đề xuất trong paper *[[Lightweight Gaze Estimation Model Via Fusion Global Information]]* (Zhang Cheng, Yanxia Wang — Chongqing Normal University; [arXiv:2411.18064](https://arxiv.org/abs/2411.18064), 2024). Ý tưởng cốt lõi: **đưa thông tin toàn cục trực tiếp vào CNN** bằng cơ chế shifting window, thay vì chồng nhiều lớp convolution và pooling để gián tiếp nới receptive field. Mô hình chỉ có **1.51M tham số** và **0.38G FLOPs**.

## 1. Vấn đề và động cơ

- Mô hình gaze estimation độ chính xác cao thường nặng: nhiều tham số, huấn luyện lâu, hội tụ chậm.
- Chồng convolution + pooling để lấy thông tin toàn cục gây **mất thông tin** ở pooling và tăng tham số.
- ViT có cảm nhận toàn cục nhờ [[Attention Mechanism|self-attention]] nhưng **thiếu inductive bias của CNN**, cần dữ liệu lớn mới vượt CNN → cần kết hợp ưu điểm của cả hai.
- Các mô hình nhẹ trước đó có hạn chế riêng: Dilated-Net dùng dilated convolution để giảm tham số, nhưng dilation rate cao gây mất thông tin và giảm khả năng diễn giải — đặc biệt hại khi chỉ dùng ảnh vùng mắt; [[FR-Net]] dùng backbone MobileViT-v3 kèm FFT Residual Block để trích đặc trưng tần số và không gian vùng mắt.

## 2. Kiến trúc

Ảnh mặt $224\times224\times3$ → **ba Global Information Fusion Module** (Stage 1–3) → giảm chiều → **Res_CBAM** → **MLP 2 lớp** → vector hướng nhìn 3D.

### 2.1. Global Information Fusion Module (GIFM)

Mỗi stage xen kẽ hai phần:

- **CNN** (Module 1/2/3) theo cấu trúc khối tương ứng của EfficientNet — trích **đặc trưng cục bộ** hiệu quả.
- **Shifting window** (Module 4, từ Swin [[Transformer (deep learning)|Transformer]]) — **tương tác thông tin toàn cục**, nới receptive field mà không cần chồng thêm convolution/pooling.

Sau Stage 3, feature map đã giảm mẫu **16 lần** với **112 kênh**. Để không tăng đáng kể tham số và FLOPs, dữ liệu được giảm chiều và giảm mẫu trước lần tương tác toàn cục cuối, còn **96 kênh** ở mức giảm mẫu **32 lần**.

### 2.2. Res_CBAM

GIFM hợp nhất thông tin ở mức không gian nhưng bỏ qua trao đổi giữa các kênh → Res_CBAM (cải tiến từ CBAM) bổ sung cả hai chiều:

Spatial attention:

$$M_{s}(F)=\sigma(f^{7\times 7}([AvgPool(F);MaxPool(F)]))$$

[[Channel Attention|Channel attention]]:

$$M_{c}(F)=\sigma(MLP(AvgPool(F))+MLP(MaxPool(F)))$$

Res_CBAM (nhánh residual là một depthwise separable convolution $3\times3$, **không** phải $F_{in}$ nguyên bản; channel attention áp trước, spatial sau):

$$F_{res}=f^{3\times 3}_{DW}(F_{in}),\quad F'=f^{3\times 3}_{DW}(F_{in}),\quad F''=M_{c}(F')\otimes F',\quad F'''=M_{s}(F'')\otimes F'',\quad F_{out}=F_{res}+F'''$$

với $\sigma$ là sigmoid, $f^{7\times7}$ là convolution $7\times7$, $\otimes$ là nhân theo phần tử.

### 2.3. Đầu hồi quy

Lớp fully connected tăng lên **hai lớp**, lớp ẩn **32** neuron, để tăng khả năng khớp phi tuyến; đầu ra là vector 3D.

## 3. Huấn luyện

- Đầu vào $224\times224\times3$, đầu ra vector 3D, hàm mất mát **L1-loss**.
- **Pre-training trên ETH-XGaze:** batch size 64, 30 epoch, weight decay 0.5, decay step 10; **Cyclical Learning Rate** với base_lr 0.0001, max_lr 0.0005, step size 5; AdamW, betas (0.88, 0.99); warm-up tuyến tính 3 epoch.
- **Huấn luyện trên từng dataset** (Adam, betas (0.88, 0.999), warm-up tuyến tính 5 epoch):

| Dataset | Batch size | Epoch | Learning rate | Weight decay / decay step |
|---|---|---|---|---|
| Gaze360 | 32 | 60 | 0.0005 | không decay |
| MPIIFaceGaze | 64 | 80 | 0.0005 | 0.5 / 60 |
| EyeDiap | 12 | 50 | 0.0005 | không decay |
| RT-Gene | 32 | 50 | 0.0005 | không decay |

- **Protocol đánh giá:** leave-one-out cross-validation cho MPIIFaceGaze, 4-fold cho [[EYEDIAP|EyeDiap]], 3-fold cho RT-Gene (ba dataset này không tách sẵn train/test).
- **Riêng EyeDiap** (dữ liệu nhỏ, dễ overfit) dùng dropout giảm tuyến tính ở Stage 1/2/3 là **0.09 / 0.06 / 0.03** — tránh overfit đặc trưng mức thấp mà vẫn giữ ngữ nghĩa mức cao.

## 4. Dataset (Table I của paper)

| Dataset | Subject | Tổng | Head pose (yaw, pitch) | Gaze (yaw, pitch) | Năm |
|---|---|---|---|---|---|
| ETH-XGaze (pre-training) | 110 (47 nữ, 63 nam) | 915K | ±80°, ±80° | ±120°, ±70° | 2020 |
| Gaze360 | 238 (53 trong nhà, 185 ngoài trời) | 172K | ±90°, N/A | ±140°, -50° | 2019 |
| MPIIFaceGaze | 15 | 45K | ±15°, 30° | ±20°, ±20° | 2017 |
| EyeDiap | 14 | 14K | ±15°, 30° | ±25°, 20° | 2014 |
| RT-Gene | 15 | 92K | ±40°, ±40° | ±40°, -40° | 2018 |

ETH-XGaze được thu trong phòng thí nghiệm bằng máy ảnh SLR, 15 điều kiện chiếu sáng. Phần thân bài ghi EyeDiap là 16k ảnh còn bảng ghi 14K; paper giải thích dữ liệu đã qua tiền xử lý nên số lượng khác bản gốc.

## 5. Kết quả

### 5.1. So với phương pháp kinh điển (Table II, sai số góc)

| Phương pháp | Gaze360 | EyeDiap | RT-Gene | MPIIFaceGaze | Năm |
|---|---|---|---|---|---|
| Dilated-Net | 13.73° | 6.19° | 8.38° | 4.42° | 2018 |
| Gaze360 | 11.04° | 5.36° | 7.06° | 4.06° | 2019 |
| CA-Net | 11.20° | 5.27° | 8.27° | 4.27° | 2020 |
| LeViT-128S | N/A | 5.62° | N/A | 5.33° | 2021 |
| T2T-ViT-7 | N/A | 5.54° | N/A | 4.99° | 2021 |
| GazeTR | 10.62° | 5.17° | 6.55° | 4.00° | 2022 |
| L2CS | 10.41° | N/A | N/A | 3.92° | 2022 |
| SwAT | 11.60° | N/A | N/A | 5.00° | 2022 |
| EFE | N/A | N/A | N/A | 4.40° | 2023 |
| GazeCaps | **10.04°** | 5.44° | 6.92° | 4.06° | 2023 |
| **FGI-Net** | 10.50° | **5.15°** | **6.02°** | **3.74°** | 2024 |

So với GazeCaps (mô hình mới nhất trong bảng), FGI-Net giảm **87.1%** tham số và **79.1%** FLOPs; so với [[GazeTR]] giảm **86.7%** tham số, **79.2%** FLOPs, và tốt hơn trên mọi dataset — đặc biệt RT-Gene cải thiện **8%**.

### 5.2. So với mô hình nhẹ (Table III)

| Phương pháp | MPIIFaceGaze | EyeDiap | Tham số (M) | FLOPs (G) |
|---|---|---|---|---|
| Dilated-Net | 4.42° | 6.19° | 3.92 | 3.15 |
| LeViT-128S | 5.33° | 5.62° | 7.00 | 0.28 |
| T2T-ViT-7 | 4.99° | 5.54° | 4.00 | 0.98 |
| **FGI-Net** | **3.74°** | **5.15°** | **1.51** | 0.38 |

Tham số của FGI-Net giảm **ít nhất 61.5%** so với các mô hình nhẹ này.

### 5.3. Tốc độ hội tụ (Table IV)

| Mô hình | Backbone | Tham số (M) | FLOPs (G) |
|---|---|---|---|
| ResNet | ResNet18 (CNN) | 11.18 | 1.82 |
| Swin | Swin-T (Transformer) | 27.52 | 4.37 |
| GazeTR | CNN + Transformer | 11.42 | 1.83 |
| **FGI-Net** | CNN và Transformer xen kẽ | **1.51** | **0.38** |

Khi đạt độ chính xác tốt nhất trên Gaze360 và EyeDiap, FGI-Net cần ít hơn **25%** và **37.5%** số vòng huấn luyện so với GazeTR. Trên cả dataset lớn (RT-Gene) lẫn nhỏ (EyeDiap), FGI-Net hội tụ nhanh hơn và dao động ít hơn; ResNet18 hội tụ tương đương trên dataset lớn nhưng kém đi trên dataset nhỏ.

### 5.4. Ablation (Table V)

| Cấu hình | Gaze360 | EyeDiap | RT-Gene | MPIIFaceGaze |
|---|---|---|---|---|
| FGI-Net đầy đủ | 10.50° | 5.15° | 6.02° | 3.74° |
| bỏ residual | 10.87° | 5.32° | 6.06° | 3.86° |
| bỏ Res_CBAM | 10.93° | 5.24° | 6.16° | 3.80° |

## 6. Đóng góp (theo paper)

- **Global Information Fusion module:** trích đặc trưng mạnh, học trọng số kênh thích nghi, và nhờ shifting window thực hiện tương tác thông tin toàn cục để khai thác đặc trưng liên quan tới hướng nhìn.
- **Thực nghiệm rộng:** vừa nhẹ vừa chính xác hơn → thuận lợi khi triển khai ở môi trường hạn chế tài nguyên, đặc biệt thiết bị di động và hệ nhúng.

## 7. Hạn chế và hướng phát triển

- Trên Gaze360, FGI-Net (10.50°) chưa tốt bằng GazeCaps (10.04°).
- Hướng tiếp theo của tác giả: tích hợp **Capsule Network** — đầu vào và đầu ra đều là vector nên giữ được quan hệ vị trí tương đối giữa các đặc trưng.

## 8. Liên hệ với dự án ERCF

Cùng mục tiêu gaze estimation nhẹ và cùng triết lý kết hợp attention không gian với ngữ cảnh toàn cục như [[ERCF (Eye-ROI Context Fusion)]]. FGI-Net đẩy giới hạn nhẹ xa hơn (1.51M tham số so với khoảng 11.6M của pipeline ResNet-18) bằng cách bỏ backbone ResNet sâu, thay bằng CNN nông xen kẽ khối Swin.

> [!note] Kết quả nội bộ (thử nghiệm của dự án, không có trong paper)
> Mô hình ROI-CA: khoảng 2.86° test và 3.25° validation trên một Proof-of-Concept 3-fold MPIIFaceGaze.

Hai số trên **chưa so sánh được** với con số 3.74° của FGI-Net: khác protocol (FGI-Net dùng leave-one-out 15 người), và theo nguyên tắc ở [[ERCF — Thiết kế thí nghiệm và đánh giá]], kết quả trên fold phát triển không phải bằng chứng test độc lập.

## Liên quan
- [[iTracker]]
- [[Appearance-Based Gaze Estimation]]

## Cập nhật [2026-12-06]

FGI-Net là một mô hình ước lượng hướng nhìn (gaze estimation) trọng lượng nhẹ, tối ưu hóa về số lượng tham số và hiệu suất tính toán thông qua kiến trúc kết hợp CNN và Transformer.

## Kiến trúc Mô hình
FGI-Net được thiết kế dựa trên EfficientNet nhằm tận dụng ưu điểm của phương pháp composite scaling trong tác vụ [[Appearance-Based Gaze Estimation]]. Mô hình kết hợp khả năng trích xuất đặc trưng của CNN và trường thụ cảm lớn của Swin Transformer bằng cách luân phiên giữa hai cấu trúc này.

Các thành phần chính của FGI-Net bao gồm:
- **Mô-đun [[Global Information Fusion module]]**: Gồm Stage 1, Stage 2 và Stage 3. Trong các mô-đun này, FGI-Net sử dụng linear decay dropout để ngăn chặn hiện tượng quá khớp (overfitting) của các đặc trưng cấp thấp và tránh mất mát ngữ nghĩa cấp cao.
- **[[Res_CBAM]]**: Được triển khai tại Module 5.
- **MLP ([[Multi-Layer Perceptron]])**: Lớp fully connected được mở rộng thành hai lớp với số neuron ở lớp ẩn là 32 nhằm cải thiện khả năng khớp phi tuyến.

Thông số kỹ thuật của backbone (Alternating CNN and Transformer) đạt:
- **Parameters**: $1.51\text{M}$
- **FLOPs**: $0.38\text{G}$

## Cấu hình Thực nghiệm
Quá trình huấn luyện và đánh giá FGI-Net được thiết lập với các thông số sau:
- **Dữ liệu đầu vào**: Ảnh kích thước $224 \times 224 \times 3$.
- **Kết quả đầu ra**: Vector 3D.
- **Hàm mất mát**: L1-loss.
- **Chỉ số đánh giá**: Angular error (sai số góc), Parameters (số tham số) và FLOPs.

| Tập dữ liệu | Sai số góc (Angular Error) |
| :--- | :--- |
| MPIIFaceGaze (M) | $3.74^{\circ}$ |
| EyeDiap (E) | $5.15^{\circ}$ |
| RT-Gene (R) | $6.02^{\circ}$ |
| Gaze360 (G) | $10.50^{\circ}$ |

### So sánh hiệu năng
Khi đối chiếu với các mô hình khác trong [[Gaze Estimation Benchmark Results (MPIIGaze & Gaze360)]], FGI-Net thể hiện ưu thế vượt trội về độ tinh gọn và hiệu suất:

**1. So với GazeCaps:**
- **Độ chính xác**: Cải thiện sai số góc lần lượt $0.32^{\circ}$ (MPIIFaceGaze), $0.29^{\circ}$ (EyeDiap) và $0.90^{\circ}$ (RT-Gene).
- **Độ phức tạp**: Giảm $87.1\%$ số lượng tham số và $79.1\%$ FLOPs.

**2. So với GazeTR:**
- **Hiệu suất**: Đạt kết quả tốt hơn trên tất cả các dataset, đặc biệt cải thiện $8\%$ hiệu suất trên tập RT-Gene.
- **Độ phức tạp**: Sử dụng ít hơn $86.7\%$ tham số và $79.2\%$ FLOPs.
- **Tốc độ hội tụ**: Để đạt độ chính xác tối ưu, FGI-Net cần số vòng lặp huấn luyện ít hơn $25\%$ trên Gaze360 và ít hơn $37.5\%$ trên EyeDiap.