---
type: concept
tags:
- type/concept
sources:
- 2026-10-03_arxiv_220303339_L2CS-Net_Fine-Grained_Gaze_Est
- 2026-10-03_arxiv_241118064_Lightweight_Gaze_Estimation_Mo
updated: '2026-12-06'
status: draft
source_count: 2
aliases:
- MPIIGaze Benchmark
- Gaze360 Evaluation Results
- Kết quả thực nghiệm ước lượng ánh nhìn
- '- Kết quả Benchmark Ước lượng Ánh nhìn'
summary: "Tổng hợp kết quả benchmark sai số góc trung bình của các mô hình appearance-based gaze estimation trên MPIIGaze và Gaze360."
---

# Gaze Estimation Benchmark Results (MPIIGaze & Gaze360)

Trang thông tin tổng hợp kết quả đánh giá hiệu năng (benchmark) của các mô hình [[Appearance-Based Gaze Estimation]] trên hai tập dữ liệu tiêu chuẩn là [[Gaze Estimation Datasets|MPIIGaze]] (bao gồm biến thể MPIIFaceGaze) và Gaze360.

Tổng hợp sai số góc trung bình (mean angular error) của các kiến trúc SOTA như [[L2CS-Net]], CA-Net, và RT-Gene trên các tập dữ liệu [[Gaze Estimation Datasets]].

## Kết quả trên tập dữ liệu MPIIFaceGaze và MPIIGaze

Trong các thử nghiệm [[Appearance-Based Gaze Estimation]], độ chính xác của mô hình thường được đo bằng sai số góc trung bình (angular error), tính bằng độ (°). Các mô hình từ kiến trúc cơ bản như [[iTracker]] (dựa trên [[AlexNet]]) đến các phương pháp tiên tiến hơn như AGE-Net đều được đánh giá trên [[Gaze Estimation Datasets|MPIIGaze]] và MPIIFaceGaze.

Dưới đây là bảng so sánh chi tiết hiệu năng của các mô hình:

| Mô hình (Model) | MPIIFaceGaze (°) | MPIIGaze (°) | Ghi chú |
| :--- | :---: | :---: | :--- |
| iTracker ([[AlexNet]]) / et) [16] | 5.6° | 5.6° | Mô hình cơ bản |
| MeNets [17] | 4.9° | 4.9° | |
| [[Full-Face Gaze Estimation (Spatial Weights CNN)]] [15] | 4.8° | 4.8° | Sử dụng trọng số không gian |
| Dilated-Net [7] | 4.8° | 4.8° | |
| RT-Gene (1 model) [11] | 4.8° | 4.8° | |
| GEDDNet [18] | 4.5° | 4.5° | |
| RT-Gene (4 ensemble) [11] | 4.3° | 4.3° | Phương pháp Ensemble |
| Bayesian Approach [20] | 4.3° | 4.3° | Tiếp cận xác suất |
| FAR-Net [19] | 4.3° | 4.3° | |
| CA-Net [6] | 4.1° | 4.1° | |
| AGE-Net [5] | 4.09° | 4.09° | Hiệu năng cao nhất trong danh sách |

## Kết quả trên tập dữ liệu Gaze360

Tập dữ liệu Gaze360 cung cấp môi trường đánh giá thách thức hơn với phạm vi quan sát rộng. Các mô hình được thử nghiệm trên hai phân đoạn chính: **Front 180°** (nhìn phía trước trong phạm vi 180 độ) và **Front Facing** (nhìn trực diện). 

Kết quả thực nghiệm cho thấy sự chênh lệch đáng kể về độ chính xác giữa các kiến trúc:

| Mô hình (Model) | Front 180° (°) | Front Facing (°) |
| :--- | :---: | :---: |
| [[Full-Face Gaze Estimation (Spatial Weights CNN)]] | 14.99° | Không có kết quả |
| Dilated-Net | 13.73° | Không có kết quả |
| RT-Gene (4 ensemble) | 12.26° | Không có kết quả |
| CA-Net | 12.26° | Không có kết quả |
| Gaze360 (LSTM) [9] | 11.4° | 11.1° |

Trong các thử nghiệm này, mô hình Gaze360 sử dụng kiến trúc LSTM đạt kết quả tối ưu nhất với sai số $11.4^\circ$ cho Front 180° và $11.1^\circ$ cho Front Facing. Các mô hình khác như CA-Net và RT-Gene (4 ensemble) đạt mức sai số tương đương nhau tại $12.26^\circ$ trên phạm vi Front 180°, nhưng không cung cấp dữ liệu cho phân đoạn Front Facing trong các báo cáo liên quan. Việc so sánh này giúp xác định khả năng tổng quát hóa của các mô hình trong các điều kiện hình học phức tạp được mô tả trong [[ERCF v2 — Self-Localized Geometry-Conditioned Gaze Refinement]].

## Liên quan
- [[ImageNet Benchmark and Datasets]]
- [[Appearance-Based Gaze Estimation — Bảng số liệu (nguồn)]]
- [[TabletGaze]]
- [[GazeTR — Bảng số liệu (nguồn)]]
- [[MPIIGaze]]
- [[GazeTR Benchmarks]]

## Cập nhật [2026-12-06]

Tổng hợp kết quả đánh giá hiệu suất (sai số góc) và đặc tính tính toán (số tham số, FLOPs) của các mô hình ước lượng ánh nhìn (gaze estimation) trên các bộ dữ liệu chuẩn MPIIFaceGaze, Gaze360, [[EYEDIAP|EyeDiap]] và RT-Gene.

**Aliases:**
- Kết quả Benchmark Ước lượng Ánh nhìn
- Gaze Estimation Performance Metrics
- MPIIGaze & Gaze360 Benchmark Results

Các kết quả được báo cáo dựa trên bốn bộ dữ liệu chính trong lĩnh vực ước lượng ánh nhìn dựa trên ngoại hình (appearance-based gaze estimation):
1.  **MPIIFaceGaze (M)**: Bộ dữ liệu chuẩn để đánh giá độ chính xác trên khuôn mặt.
2.  **Gaze360 (G)**: Bộ dữ liệu tập trung vào các góc nhìn đa chiều.
3.  **EyeDiap (E)**: Bộ dữ liệu chuyên biệt cho vùng mắt.
4.  **RT-Gene (R)**: Bộ dữ liệu thực tế (real-time) với điều kiện biến đổi.

Các mô hình được so sánh bao gồm các kiến trúc CNN truyền thống, Transformer, và các mô hình kết hợp (hybrid) như [[GazeTR]] và [[FGI-Net (Lightweight Gaze Estimation Model)]].

Bảng dưới đây tổng hợp sai số góc trung bình (đơn vị: độ) của các mô hình trên bốn bộ dữ liệu. Các giá trị thấp hơn thể hiện hiệu suất tốt hơn.

| Mô hình | Gaze360 (G) | EyeDiap (E) | RT-Gene (R) | MPIIFaceGaze (M) |
| :--- | :---: | :---: | :---: | :---: |
| **Dilated-Net** | 13.73° | 6.19° | 8.38° | 4.42° |
| **Gaze360** | 11.04° | 5.36° | 7.06° | 4.06° |
| **CA-Ne** | 11.20° | 5.27° | 8.27° | 4.27° |
| **LeViT-128S** | - | 5.62° | - | 5.33° |
| **T2T-ViT-7** | - | 5.54° | - | 4.99° |
| **GazeTR** | 10.62° | 5.17° | 6.55° | 4.00° |
| **Residual** | 10.87° | 5.32° | 6.06° | 3.86° |
| **Res_CBAM** | 10.93° | 5.24° | 6.16° | 3.80° |

*Lưu ý:*
- Các mô hình **LeViT-128S** và **T2T-ViT-7** chỉ có dữ liệu đánh giá trên EyeDiap và MPIIFaceGaze trong nguồn tham khảo.
- **GazeTR** đạt sai số thấp nhất trên Gaze360 (10.62°) và RT-Gene (6.55°) trong nhóm các mô hình được liệt kê có đầy đủ dữ liệu.
- **Res_CBAM** (sử dụng module [[Res_CBAM]]) đạt sai số thấp nhất trên MPIIFaceGaze (3.80°) và EyeDiap (5.24°) trong nhóm so sánh trực tiếp.

## Phân tích đặc tính tính toán (Parameters & FLOPs)

Hiệu suất tính toán được đo bằng số lượng tham số (Parameters, đơn vị: triệu - M) và khối lượng tính toán (FLOPs, đơn vị: giga - G). Các mô hình nhẹ (lightweight) thường được ưu tiên cho triển khai thời gian thực.

| Backbone / Mô hình | Loại kiến trúc | Parameters (M) | FLOPs (G) |
| :--- | :--- | :---: | :---: |
| **ResNet18** | CNN | 11.18 | 1.82 |
| **Swin-T** | Transformer | 27.52 | 4.37 |
| **GazeTR** | CNN + Transformer | 11.42 | 1.83 |
| **Dilated-Net** | CNN (Dilated) | 3.92 | 3.15 |
| **LeViT-128S** | Hybrid (LeViT) | 7.00 | 0.28 |
| **T2T-ViT-7** | Transformer (T2T) | 4.00 | 0.98 |

### Nhận xét về hiệu suất tính toán:
1.  **LeViT-128S** nổi bật với FLOPs thấp nhất (0.28 G) và số tham số vừa phải (7.00 M), phù hợp cho các ứng dụng cần tối ưu hóa tài nguyên.
2.  **T2T-ViT-7** có số tham số thấp (4.00 M) và FLOPs hợp lý (0.98 G), cân bằng giữa độ phức tạp và hiệu suất.
3.  **Swin-T** có số tham số và FLOPs cao nhất trong nhóm (27.52 M, 4.37 G), phản ánh độ phức tạp của [[Transformer (deep learning)|kiến trúc Transformer]].
4.  **Dilated-Net** có số tham số thấp nhất (3.92 M) nhưng FLOPs cao hơn so với LeViT-128S và T2T-ViT-7 (3.15 G), do đặc tính của các lớp dilated convolution.
5.  **GazeTR** kết hợp CNN và Transformer, đạt được sự cân bằng với 11.42 M tham số và 1.83 G FLOPs, tương đương với ResNet18 về mặt tính toán nhưng có hiệu suất góc nhìn tốt hơn trên Gaze360.

Khi xem xét cả hiệu suất (sai số góc) và độ phức tạp tính toán:
- **Res_CBAM** và **Residual** (dựa trên ResNet18) đạt sai số góc rất thấp trên MPIIFaceGaze (3.80° và 3.86°) với chi phí tính toán hợp lý (1.82 G FLOPs).
- **GazeTR** cung cấp hiệu suất tốt trên nhiều bộ dữ liệu (đặc biệt là Gaze360 và RT-Gene) với chi phí tính toán tương đương ResNet18.
- **LeViT-128S** và **T2T-ViT-7** là các lựa chọn tối ưu cho các hệ thống có hạn chế về năng lực xử lý, mặc dù chúng không được đánh giá đầy đủ trên Gaze360 và RT-Gene trong dữ liệu này.

Các kết quả này cung cấp cơ sở để lựa chọn mô hình phù hợp tùy thuộc vào yêu cầu về độ chính xác và tài nguyên phần cứng, liên quan đến các nghiên cứu về [[Appearance-Based Gaze Estimation]] và [[Gaze Estimation Datasets]].