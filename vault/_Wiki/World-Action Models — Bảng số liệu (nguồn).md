---
type: concept
summary: Bảng số liệu nguyên văn từ nguồn của World-Action Models.
tags:
- type/concept
- type/source-tables
sources:
- 2026-10-04_arxiv_260903602_SV-WAM_An_Efficient_Surround-V
updated: '2026-12-06'
status: draft
source_count: 1
aliases: []
---

# World-Action Models — Bảng số liệu (nguồn)

Bảng số liệu chép **nguyên văn** từ nguồn của [[World-Action Models]] (0 LLM — không qua tóm tắt, không mất số). Diễn giải nằm ở trang chính.

| Method | Ref. | Input | NC $\uparrow$ | DAC $\uparrow$ | DDC $\uparrow$ | TLC $\uparrow$ | EP $\uparrow$ | TTC $\uparrow$ | LK $\uparrow$ | HC $\uparrow$ | EC $\uparrow$ | EPDMS $\uparrow$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ReCogDrive ( Li et al. 2026c ) | ICLR’26 | C $\times$ 1 | 98.3 | 95.2 | 99.5 | 99.8 | 87.1 | 97.5 | 96.6 | 98.3 | 86.5 | 83.6 |
| Epona $\dagger$ ( Zhang et al. 2025 ) | ICCV’25 | C $\times$ 1 | 97.1 | 95.7 | 99.3 | 99.7 | 88.6 | 96.3 | 97.0 | 98.0 | 67.8 | 85.1 |
| DriveVLA-W0 $\dagger$ ( Li et al. 2026b ) | ICLR’26 | C $\times$ 1 | 98.3 | 95.0 | 99.4 | 99.9 | 86.6 | 97.8 | 97.7 | 98.4 | 82.4 | 86.7 |
| PWM $\dagger$ ( Zhao et al. 2025 ) | NeurIPS’25 | C $\times$ 1 | 98.8 | 95.9 | 99.4 | 99.9 | 86.4 | 98.4 | 97.6 | 98.3 | 85.3 | 88.2 |
| DriveLaW $\dagger$ ( Xia et al. 2026 ) | CVPR’26 | C $\times$ 1 | 98.8 | 96.9 | 99.6 | 99.8 | 87.4 | 98.3 | 97.7 | 98.4 | 80.2 | 88.9 |
| EponaV2 $\dagger$ ( Xu et al. 2026 ) | arXiv’26 | C $\times$ 1 | 98.5 | 97.4 | 99.5 | 99.9 | 87.9 | 98.1 | 97.7 | 98.2 | 77.4 | 88.9 |
| Ours $\dagger$ | – | C $\times$ 1 | 98.4 | 98.4 | 99.1 | 99.8 | 85.5 | 97.8 | 95.9 | 98.4 | 86.5 | 89.3 |
| AutoDrive-P3 ( Ye et al. 2026b ) | ICLR’26 | C $\times$ 3 | 99.1 | 97.4 | 99.2 | 99.8 | 88.0 | 98.7 | 96.3 | 98.3 | 85.5 | 89.9 |
| WoTE $\dagger$ ( Li et al. 2025 ) | ICCV’25 | C $\times$ 3&L | 98.5 | 96.8 | 98.8 | 99.8 | 86.1 | 97.9 | 95.5 | 98.3 | 82.9 | 87.7 |
| DiffusionDrive ( Liao et al. 2025 ) | CVPR’25 | C $\times$ 3&L | 98.2 | 96.2 | 99.5 | 99.8 | 87.4 | 97.3 | 96.9 | 98.4 | 87.7 | 88.2 |
| Ours $\dagger$ | – | C $\times$ 3 | 98.7 | 99.1 | 99.4 | 99.8 | 86.1 | 98.1 | 96.5 | 98.4 | 86.6 | 90.5 |
| Ours $\dagger$ | – | C $\times$ 6 | 98.6 | 98.8 | 99.6 | 99.9 | 86.8 | 98.3 | 97.8 | 98.4 | 88.4 | 91.0 | 

| Method | nuS. FT | Ref | Input | L2 (m) $\downarrow$ | L2 (m) $\downarrow$ | L2 (m) $\downarrow$ | L2 (m) $\downarrow$ | Collision Rate (%) $\downarrow$ | Collision Rate (%) $\downarrow$ | Collision Rate (%) $\downarrow$ | Collision Rate (%) $\downarrow$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Method | nuS. FT | Ref | Input | 1s | 2s | 3s | Avg. | 1s | 2s | 3s | Avg. |
| UniAD ( Hu et al. 2023b ) | ✓ | CVPR’23 | C $\times$ 6 | 0.48 | 0.96 | 1.65 | 1.03 | 0.05 | 0.17 | 0.71 | 0.31 |
| VAD-Base ( Jiang et al. 2023 ) | ✓ | ICCV’23 | C $\times$ 6 | 0.54 | 1.15 | 1.98 | 1.22 | 0.04 | 0.39 | 1.17 | 0.53 |
| GenAD ( Zheng et al. 2024b ) | ✓ | ECCV’24 | C $\times$ 6 | 0.36 | 0.83 | 1.55 | 0.91 | 0.06 | 0.23 | 1.00 | 0.43 |
| Doe-1 ( Zheng et al. 2024c ) | ✓ | arXiv’24 | C $\times$ 1 | 0.50 | 1.18 | 2.11 | 1.26 | 0.04 | 0.37 | 1.19 | 0.53 |
| Epona $\dagger$ ( Zhang et al. 2025 ) | ✓ | ICCV’25 | C $\times$ 1 | 0.61 | 1.17 | 1.98 | 1.25 | 0.01 | 0.22 | 0.85 | 0.36 |
| DriveLaW $\dagger$ ( Xia et al. 2026 ) | ✓ | CVPR’26 | C $\times$ 1 | 0.44 | 1.10 | 1.91 | 1.15 | 0.15 | 0.10 | 0.48 | 0.24 |
| DriveVLA-W0 $\dagger$ ( Li et al. 2026b ) | $\times$ | ICLR’26 | C $\times$ 1 | 0.43 | 1.26 | 2.60 | 1.43 | 0.22 | 0.66 | 1.42 | 0.77 |
| PWM $\dagger$ ( Zhao et al. 2025 ) | $\times$ | NeurIPS’25 | C $\times$ 1 | 2.06 | 3.91 | 6.00 | 3.99 | 0.12 | 0.15 | 0.86 | 0.36 |
| Ours $\dagger$ | $\times$ | – | C $\times$ 6 | 0.31 | 0.80 | 1.57 | 0.89 | 0.07 | 0.13 | 0.27 | 0.16 | 
| Video Sup. | DAC-reg | FT | DAC $\uparrow$ | EPDMS $\uparrow$ |
|---|---|---|---|---|
| $\times$ | $\times$ | $\times$ | 93.4 | 83.1 |
| ✓ | $\times$ | $\times$ | 95.6 | 87.7 |
| ✓ | ✓ | $\times$ | 98.6 | 90.1 |
| ✓ | ✓ | ✓ | 98.8 | 91.0 | 

| Method | NC $\uparrow$ | DAC $\uparrow$ | EP $\uparrow$ | TTC $\uparrow$ | C $\uparrow$ | PDMS $\uparrow$ |
|---|---|---|---|---|---|---|
| TransFuser ( Prakash et al. 2021 ) | 97.7 | 92.8 | 79.2 | 92.8 | 100.0 | 84.0 |
| DiffusionDrive ( Liao et al. 2025 ) | 98.2 | 96.2 | 82.2 | 94.7 | 100.0 | 88.1 |
| VGGDrive ( Wang et al. 2026a ) | 98.6 | 96.3 | 82.9 | 95.6 | 100.0 | 88.8 |
| ResWorld ( Zhang et al. 2026 ) | 98.9 | 96.5 | 83.1 | 95.6 | 100.0 | 89.0 |
| MeanFuser ( Wang et al. 2026b ) | 98.6 | 97.0 | 82.8 | 95.0 | 100.0 | 89.0 |
| AutoVLA ( Zhou et al. 2025 ) | 98.4 | 95.6 | 81.9 | 98.0 | 99.9 | 89.1 |
| DriveVLA-W0 (Anchor) ( Li et al. 2026b ) | 98.7 | 99.1 | 83.3 | 95.3 | 99.3 | 90.2 |
| AutoDrive-P3 ( Ye et al. 2026b ) | 99.1 | 97.4 | 84.8 | 96.5 | 100.0 | 90.6 |
| ReCogDrive ( Li et al. 2026c ) | 97.9 | 97.3 | 87.3 | 94.9 | 100.0 | 90.8 |
| SafeDrive ( Kim et al. 2026 ) | 99.5 | 99.0 | 84.3 | 97.2 | 100.0 | 91.6 |
| DrivingGPT ( Chen et al. 2025 ) | 98.9 | 90.7 | 79.7 | 94.9 | 95.6 | 82.4 |
| World4Drive ( Zheng et al. 2025 ) | 97.4 | 94.3 | 79.9 | 92.8 | 100.0 | 85.1 |
| WorldRFT ( Yang et al. 2026 ) | 97.8 | 96.8 | 81.7 | 94.0 | 100.0 | 87.8 |
| Epona ( Zhang et al. 2025 ) | 97.9 | 95.1 | 80.4 | 93.8 | 99.9 | 86.2 |
| DriveVLA-W0 (Flow) ( Li et al. 2026b ) | 98.4 | 95.3 | 80.9 | 95.2 | 100.0 | 87.2 |
| PWM ( Zhao et al. 2025 ) | 98.6 | 95.9 | 81.8 | 95.4 | 100.0 | 88.1 |
| DriveVLA-W0 (Query) ( Li et al. 2026b ) | 98.7 | 96.2 | 82.2 | 95.5 | 100.0 | 88.4 |
| DriveLaW ( Xia et al. 2026 ) | 99.0 | 97.1 | 81.3 | 96.7 | 100.0 | 89.1 |
| EponaV2 ( Xu et al. 2026 ) | 98.6 | 97.9 | 84.8 | 95.7 | 100.0 | 90.4 |
| Ours | 98.6 | 98.6 | 83.9 | 95.1 | 100.0 | 90.2 | 
| Method | Stage | NC $\uparrow$ | DAC $\uparrow$ | DDC $\uparrow$ | TLC $\uparrow$ | EP $\uparrow$ | TTC $\uparrow$ | LK $\uparrow$ | HC $\uparrow$ | EC $\uparrow$ | EPDMS $\uparrow$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LTF ( Prakash et al. 2021 ) | 1 | 96.2 | 79.6 | 99.1 | 99.6 | 84.1 | 95.1 | 94.2 | 97.6 | 79.1 | 25.1 |
| LTF ( Prakash et al. 2021 ) | 2 | 77.8 | 70.2 | 84.3 | 98.1 | 85.1 | 75.7 | 45.4 | 95.7 | 76.0 | 25.1 |
| LTFv6 ( Nguyen et al. 2026 ) | 1 | 96.6 | 86.7 | 99.2 | 99.6 | 84.5 | 95.1 | 94.4 | 97.8 | 76.4 | 31.9 |
| LTFv6 ( Nguyen et al. 2026 ) | 2 | 79.9 | 75.6 | 86.3 | 97.9 | 89.6 | 76.1 | 50.1 | 95.2 | 66.7 | 31.9 |
| RAP ( Feng et al. 2026 ) | 1 | 97.1 | 94.4 | 98.8 | 99.8 | 83.9 | 96.9 | 94.7 | 96.4 | 66.2 | 39.6 |
| RAP ( Feng et al. 2026 ) | 2 | 83.2 | 83.9 | 87.4 | 98.0 | 86.9 | 80.4 | 52.3 | 95.2 | 52.4 | 39.6 |
| DriveVLA-W0 ( Li et al. 2026b ) | 1 | 96.8 | 83.3 | 99.0 | 99.6 | 84.6 | 95.3 | 96.4 | 97.6 | 78.2 | 24.4 |
| DriveVLA-W0 ( Li et al. 2026b ) | 2 | 76.8 | 64.3 | 79.9 | 98.3 | 89.2 | 75.0 | 46.8 | 95.8 | 53.1 | 24.4 |
| DriveLaW ( Xia et al. 2026 ) | 1 | 97.3 | 89.1 | 99.2 | 99.6 | 84.3 | 97.1 | 96.2 | 97.8 | 67.6 | 30.6 |
| DriveLaW ( Xia et al. 2026 ) | 2 | 82.5 | 67.6 | 83.5 | 98.1 | 84.8 | 78.5 | 45.8 | 96.4 | 57.3 | 30.6 |
| EponaV2 ( Xu et al. 2026 ) | 1 | 97.3 | 90.7 | 99.4 | 100.0 | 83.3 | 97.3 | 97.3 | 97.6 | 60.9 | 36.1 |
| EponaV2 ( Xu et al. 2026 ) | 2 | 83.6 | 78.0 | 88.0 | 98.9 | 86.0 | 80.3 | 50.1 | 96.1 | 52.0 | 36.1 |
| Ours | 1 | 96.6 | 94.9 | 98.8 | 99.8 | 82.5 | 96.9 | 97.1 | 97.8 | 84.4 | 36.1 |
| Ours | 2 | 82.9 | 75.8 | 84.3 | 98.0 | 82.1 | 79.1 | 48.2 | 96.4 | 80.1 | 36.1 | 
| Method | nuS. FT | Ref | Input | L2 (m) $\downarrow$ | L2 (m) $\downarrow$ | L2 (m) $\downarrow$ | L2 (m) $\downarrow$ | Collision Rate (%) $\downarrow$ | Collision Rate (%) $\downarrow$ | Collision Rate (%) $\downarrow$ | Collision Rate (%) $\downarrow$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Method | nuS. FT | Ref | Input | 1s | 2s | 3s | Avg. | 1s | 2s | 3s | Avg. |
| ST-P3 ( Hu et al. 2022 ) | ✓ | ECCV’22 | C $\times$ 6 | 1.33 | 2.11 | 2.90 | 2.11 | 0.23 | 0.62 | 1.27 | 0.71 |
| UniAD ( Hu et al. 2023b ) | ✓ | CVPR’23 | C $\times$ 6 | 0.48 | 0.96 | 1.65 | 1.03 | 0.05 | 0.17 | 0.71 | 0.31 |
| OccNet ( Tong et al. 2023 ) | ✓ | ICCV’23 | C $\times$ 6 | 1.29 | 2.13 | 2.99 | 2.14 | 0.21 | 0.59 | 1.37 | 0.72 |
| OccWorld ( Zheng et al. 2024a ) | ✓ | ECCV’24 | C $\times$ 6 | 0.52 | 1.27 | 2.41 | 1.40 | 0.12 | 0.40 | 2.08 | 0.87 |
| VAD-Tiny ( Jiang et al. 2023 ) | ✓ | ICCV’23 | C $\times$ 6 | 0.60 | 1.23 | 2.06 | 1.30 | 0.31 | 0.53 | 1.33 | 0.72 |
| VAD-Base ( Jiang et al. 2023 ) | ✓ | ICCV’23 | C $\times$ 6 | 0.54 | 1.15 | 1.98 | 1.22 | 0.04 | 0.39 | 1.17 | 0.53 |
| GenAD ( Zheng et al. 2024b ) | ✓ | ECCV’24 | C $\times$ 6 | 0.36 | 0.83 | 1.55 | 0.91 | 0.06 | 0.23 | 1.00 | 0.43 |
| Doe-1 ( Zheng et al. 2024c ) | ✓ | arXiv’24 | C $\times$ 1 | 0.50 | 1.18 | 2.11 | 1.26 | 0.04 | 0.37 | 1.19 | 0.53 |
| Epona ( Zhang et al. 2025 ) | ✓ | ICCV’25 | C $\times$ 1 | 0.61 | 1.17 | 1.98 | 1.25 | 0.01 | 0.22 | 0.85 | 0.36 |
| DriveLaW ( Xia et al. 2026 ) | ✓ | CVPR’26 | C $\times$ 1 | 0.44 | 1.10 | 1.91 | 1.15 | 0.15 | 0.10 | 0.48 | 0.24 |
| DriveVLA-W0 ( Li et al. 2026b ) | $\times$ | ICLR’26 | C $\times$ 1 | 0.43 | 1.26 | 2.60 | 1.43 | 0.22 | 0.66 | 1.42 | 0.77 |
| PWM ( Zhao et al. 2025 ) | $\times$ | NeurIPS’25 | C $\times$ 1 | 2.06 | 3.91 | 6.00 | 3.99 | 0.12 | 0.15 | 0.86 | 0.36 |
| Ours | $\times$ | – | C $\times$ 6 | 0.31 | 0.80 | 1.57 | 0.89 | 0.07 | 0.13 | 0.27 | 0.16 | 

| $\lambda_{\mathrm{dac}}$ | EPDMS $\uparrow$ |
|---|---|
| 0.01 | 91.0 |
| 0.05 | 91.0 |
| 0.1 | 90.5 | 

**Table 10: Additional training hyper-parameter ablations on NAVSIMv2 navtest. (a) Drivable-area regularizer weight $\lambda_{\mathrm{dac}}$ ; (b) effective fine-tuning batch size. Defaults are $\lambda_{\mathrm{dac}}=0.01$ and batch size 640. [[EPDMS]] is reported as a percentage.**

| FT batch | EPDMS $\uparrow$ |
|---|---|
| 320 | 90.4 |
| 640 | 91.0 |
| 1280 | 90.9 | 

| Inference path | Input Enc. | Core Gen. | VAE Dec. | Total | Speedup |
|---|---|---|---|---|---|
| Action-only (deployed) | $\sim$ 53 ms | $\sim$ 123 ms | – | $\sim$ 176 ms | $\sim$ 4.4 $\times$ |
| Joint action– video | $\sim$ 135 ms | $\sim$ 201 ms | $\sim$ 428 ms | $\sim$ 776 ms | $\sim$ 1.0 $\times$ |

## Liên quan
- [[UniNav — Bảng số liệu (nguồn)]]