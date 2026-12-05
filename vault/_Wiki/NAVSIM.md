---
type: concept
tags:
- type/concept
sources:
- 2026-10-04_arxiv_260903602_SV-WAM_An_Efficient_Surround-V
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["NAVSIM Benchmark", "NAVSIMv1", "NAVSIMv2"]
summary: "NAVSIM là benchmark đánh giá lập kế hoạch vòng lặp kín dựa trên tập dữ liệu OpenScene từ nuPlan cho các mô hình lái xe tự hành."
---

# NAVSIM

Benchmark NAVSIM (bao gồm các phiên bản NAVSIMv1 và NAVSIMv2) được xây dựng trên OpenScene – một tập con $2\,\mathrm{Hz}$ của nuPlan với khoảng 120 giờ dữ liệu lái xe thực tế – nhằm đánh giá khả năng lập kế hoạch vòng lặp kín (closed-loop planning) cùng các mô hình như [[SV-WAM]], [[World-Action Models|World-Action Model]], [[Action-centered causal mask]], [[Drivable-area compliance regularizer]] và [[nuScenes]].

## Cấu trúc dữ liệu và Tiền xử lý OpenScene trong NAVSIM

Benchmark NAVSIM dựa trên OpenScene với các thông số lưu trữ và phân chia tập dữ liệu cụ thể:
- Tập trainval của OpenScene chứa $14\,\mathrm{GB}$ file log và hơn $2000\,\mathrm{GB}$ dữ liệu cảm biến.
- Tập test của OpenScene chứa $1\,\mathrm{GB}$ file log và $217\,\mathrm{GB}$ dữ liệu cảm biến.
- Tập mini của OpenScene chứa $1\,\mathrm{GB}$ file log và $151\,\mathrm{GB}$ dữ liệu cảm biến.

Về xử lý hình ảnh đầu vào, hình ảnh camera thô trong NAVSIM có độ phân giải $1920\times 1080$ pixels, được resize thành $455\times 256$ pixels và center-crop thành $448\times 224$ pixels. Đối với NAVSIMv2, hệ thống sử dụng pseudo-simulation để xấp xỉ các trạng thái tương lai bị dịch chuyển nhằm đánh giá khả năng phục hồi lỗi và độ nhạy với causal-confusion.

## Đánh giá trên NAVSIMv1 PDMS

Trên benchmark NAVSIMv1, các mô hình được đánh giá qua các chỉ số như [[EPDMS]] (hoặc PDMS), NC, DAC, EP, TTC, và C. Dưới đây là bảng tổng hợp kết quả của các phương pháp trên NAVSIMv1 PDMS:

| Model / Biến thể | NC $\uparrow$ | DAC $\uparrow$ | EP $\uparrow$ | TTC $\uparrow$ | C $\uparrow$ | PDMS $\uparrow$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| TransFuser | 97.7 | 92.8 | 79.2 | 92.8 | 100.0 | 84.0 |
| DrivingGPT | 98.9 | 90.7 | 79.7 | 94.9 | 95.6 | 82.4 |
| DiffusionDrive | 98.2 | 96.2 | 82.2 | 94.7 | 100.0 | 88.1 |
| VGGDrive | 98.6 | 96.3 | 82.9 | 95.6 | 100.0 | 88.8 |
| ResWorld | 98.9 | 96.5 | 83.1 | 95.6 | 100.0 | 89.0 |
| MeanFuser | 98.6 | 97.0 | 82.8 | 95.0 | 100.0 | 89.0 |
| AutoVLA | 98.4 | 95.6 | 81.9 | 98.0 | 99.9 | 89.1 |
| DriveVLA-W0 (Anchor) | 98.7 | 99.1 | 83.3 | 95.3 | 99.3 | 90.2 |
| AutoDrive-P3 | 99.1 | 97.4 | 84.8 | 96.5 | 100.0 | 90.6 |
| ReCogDrive | 97.9 | 97.3 | 87.3 | 94.9 | 100.0 | 90.8 |
| SafeDrive | 99.5 | 99.0 | 84.3 | 97.2 | 100.0 | 91.6 |
| EponaV2 | 98.6 | 97.9 | 84.8 | 95.7 | 100.0 | 90.4 |

Ngoài ra, các hệ thống như DriveLaW đạt 89.1 PDMS, PWM đạt 88.1 PDMS, và Epona đạt 86.2 PDMS trên benchmark NAVSIMv1. Riêng SafeDrive đạt các chỉ số chi tiết NC 99.5, DAC 99.0, EP 84.3, TTC 97.2, C 100.0 và tổng điểm 91.6.

## Đánh giá trên NAVSIMv2 (navtest và navhard split)

Trong NAVSIMv2, [[SV-WAM]] được đánh giá lập kế hoạch vòng lặp kín sử dụng chỉ số Extended Predictive Driver Model Score ([[EPDMS]]). Dưới đây là bảng so sánh hiệu suất của các mô hình trên NAVSIMv2 navtest:

| Model / Biến thể | NC $\uparrow$ | DAC $\uparrow$ | DDC $\uparrow$ | TLC $\uparrow$ | EP $\uparrow$ | TTC $\uparrow$ | LK $\uparrow$ | HC $\uparrow$ | EC $\uparrow$ | EPDMS $\uparrow$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| ReCogDrive | 98.3 | 95.2 | 99.5 | 99.8 | 87.1 | 97.5 | 96.6 | 98.3 | 86.5 | 83.6 |
| Epona $\dagger$ | 97.1 | 95.7 | 99.3 | 99.7 | 88.6 | 96.3 | 97.0 | 98.0 | 67.8 | 85.1 |
| DriveVLA-W0 $\dagger$ | 98.3 | 95.0 | 99.4 | 99.9 | 86.6 | 97.8 | 97.7 | 98.4 | 82.4 | 86.7 |
| WoTE $\dagger$ | 98.5 | 96.8 | 98.8 | 99.8 | 86.1 | 97.9 | 95.5 | 98.3 | 82.9 | 87.7 |
| PWM $\dagger$ | 98.8 | 95.9 | 99.4 | 99.9 | 86.4 | 98.4 | 97.6 | 98.3 | 85.3 | 88.2 |
| DiffusionDrive | 98.2 | 96.2 | 99.5 | 99.8 | 87.4 | 97.3 | 96.9 | 98.4 | 87.7 | 88.2 |
| DriveLaW $\dagger$ | 98.8 | 96.9 | 99.6 | 99.8 | 87.4 | 98.3 | 97.7 | 98.4 | 80.2 | 88.9 |
| EponaV2 $\dagger$ | 98.5 | 97.4 | 99.5 | 99.9 | 87.9 | 98.1 | 97.7 | 98.2 | 77.4 | 88.9 |
| Ours $\dagger$ (C $\times$ 1) | 98.4 | 98.4 | 99.1 | 99.8 | 85.5 | 97.8 | 95.9 | 98.4 | 86.5 | 89.3 |
| AutoDrive-P3 | 99.1 | 97.4 | 99.2 | 99.8 | 88.0 | 98.7 | 96.3 | 98.3 | 85.5 | 89.9 |
| Ours $\dagger$ (C $\times$ 3) | 98.7 | 99.1 | 99.4 | 99.8 | 86.1 | 98.1 | 96.5 | 98.4 | 86.6 | 90.5 |
| Ours $\dagger$ (C $\times$ 6) | 98.6 | 98.8 | 99.6 | 99.9 | 86.8 | 98.3 | 97.8 | 98.4 | 88.4 | 91.0 |

Đối với kịch bản đánh giá trên NAVSIMv2 navhard split, mô hình EponaV2 đạt kết quả phân tách theo các giai đoạn:
- **Stage 1**: NC 97.3, DAC 90.7, DDC 99.4, TLC 100.0, EP 83.3, TTC 97.3, LK 97.3, HC 97.6, EC 60.9 và EPDMS 36.1.
- **Stage 2**: NC 83.6, DAC 78.0, DDC 88.0, TLC 98.9, EP 86.0, TTC 80.3, LK 50.1, HC 96.1, EC 52.0 và EPDMS 36.1.