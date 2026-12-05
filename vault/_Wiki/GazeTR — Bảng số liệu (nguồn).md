---
type: concept
tags:
- type/concept
- type/source-tables
sources:
- 2026-10-03_arxiv_210514424_Gaze_Estimation_using_Transfor
updated: '2026-12-06'
status: draft
source_count: 1
summary: Bảng số liệu nguyên văn từ nguồn của L2CS-Net.
aliases: []
---

# GazeTR — Bảng số liệu (nguồn)
Bảng số liệu chép **nguyên văn** từ nguồn của [[L2CS-Net]] (0 LLM — không qua tóm tắt, không mất số). Diễn giải nằm ở trang chính.

| Methods | MPIIFaceGaze [ 11 ] | EyeDiap [ 38 ] | Gaze360 [ 39 ] | RT-Gene [ 40 ] |
|---|---|---|---|---|
| FullFace [ 11 ] | $4.93^{\circ}$ | $6.53^{\circ}$ | $14.99^{\circ}$ | $10.00^{\circ}$ |
| RT-Gene [ 40 ] | $4.66^{\circ}$ | $6.02^{\circ}$ | $12.26^{\circ}$ | $8.60~^{\circ}$ |
| Dilated-Net [ 17 ] | $4.42^{\circ}$ | $6.19^{\circ}$ | $13.73^{\circ}$ | $8.38~^{\circ}$ |
| Gaze360 [ 39 ] | $4.06^{\circ}$ | $5.36^{\circ}$ | $11.04^{\circ}$ | $7.06^{\circ}$ |
| CA-Net [ 10 ] | $4.27^{\circ}$ | $5.27^{\circ}$ | $11.20^{\circ}$ | $8.27^{\circ}$ |
| Mnist [ 15 ] | $6.39^{\circ}$ | $7.37^{\circ}$ | N/A | $14.9^{\circ}$ |
| GazeNet [ 43 ] | $5.76^{\circ}$ | $6.79^{\circ}$ | N/A | N/A |
| GazeTR-Pure | $4.74^{\circ}$ | $5.72^{\circ}$ | $13.58^{\circ}$ | $8.06^{\circ}$ |
| GazeTR-Hybrid | $\boldsymbol{4.00^{\circ}}$ | $\boldsymbol{5.17^{\circ}}$ | $\boldsymbol{10.62^{\circ}}$ | $\boldsymbol{6.55^{\circ}}$ | 
| Methods | MPIIFaceGaze [ 11 ] | MPIIFaceGaze [ 11 ] | EyeDiap [ 38 ] | EyeDiap [ 38 ] |
|---|---|---|---|---|
| Methods | POG | Gaze Direction | POG | Gaze Direction. |
| AFF-Net [ 44 ] | $4.21$ cm | $3.73^{\circ}$ | $9.25$ cm | $6.41^{\circ}$ |
| GazeTR-Hybrid (POG) | $\boldsymbol{3.6}$ cm | $\boldsymbol{3.08^{\circ}}$ | $\boldsymbol{7.81}$ cm | $\boldsymbol{5.52^{\circ}}$ |

| Hyper-Parameters | Hyper-Parameters | MPIIFaceGaze [ 11 ] | EyeDiap [ 38 ] | Gaze360 [ 39 ] | RT-Gene [ 40 ] |
|---|---|---|---|---|---|
| Layers $L$ | $L=6$ | $4.00^{\circ}$ | $5.17^{\circ}$ | $10.62^{\circ}$ | $6.55^{\circ}$ |
| Layers $L$ | $L=12$ | $3.99^{\circ}$ | $5.29^{\circ}$ | $10.82^{\circ}$ | $6.84^{\circ}$ |
| Layers $L$ | $L=24$ | $3.96^{\circ}$ | $5.31^{\circ}$ | $10.73^{\circ}$ | $6.64^{\circ}$ |
| Layers $L$ | $L=36$ | $3.97^{\circ}$ | $5.28^{\circ}$ | $10.64^{\circ}$ | $6.53^{\circ}$ |
| Heads $N$ | $N=1$ | $4.04^{\circ}$ | $5.09^{\circ}$ | $10.64^{\circ}$ | $6.86^{\circ}$ |
| Heads $N$ | $N=4$ | $3.88^{\circ}$ | $5.28^{\circ}$ | $10.56^{\circ}$ | $6.57^{\circ}$ |
| Heads $N$ | $N=8$ | $4.00^{\circ}$ | $5.17^{\circ}$ | $10.62^{\circ}$ | $6.55^{\circ}$ |
| Heads $N$ | $N=16$ | $3.90^{\circ}$ | $5.30^{\circ}$ | $10.69^{\circ}$ | $6.74^{\circ}$ |
| Input dimensions $D$ | $D=32$ | $4.00^{\circ}$ | $5.17^{\circ}$ | $10.62^{\circ}$ | $6.55^{\circ}$ |
| Input dimensions $D$ | $D=256$ | $3.93^{\circ}$ | $5.25^{\circ}$ | $10.59^{\circ}$ | $6.57^{\circ}$ |
| Input dimensions $D$ | $D=512$ | $4.07^{\circ}$ | $5.42^{\circ}$ | $11.20^{\circ}$ | $6.73^{\circ}$ |

| Methods | MPIIFaceGaze [ 11 ] | EyeDiap [ 38 ] | Gaze360 [ 39 ] | RT-Gene [ 40 ] |
|---|---|---|---|---|
| GazeTR-Hybrid ( $L=6$ ) | $4.00^{\circ}$ | $5.17^{\circ}$ | $10.62^{\circ}$ | $6.55^{\circ}$ |
| w/o self-attention | $4.19^{\circ}$ | $5.43^{\circ}$ | $10.96^{\circ}$ | $6.56^{\circ}$ |
| w/o deep convolution (6-layer conv.) | $4.45^{\circ}$ | $5.50^{\circ}$ | $12.38^{\circ}$ | $7.51^{\circ}$ |
| GazeTR-Hybrid ( $L=12$ ) | $3.99^{\circ}$ | $5.29^{\circ}$ | $10.82^{\circ}$ | $6.84^{\circ}$ |
| w/o self-attention | $4.02^{\circ}$ | $5.50^{\circ}$ | $11.12^{\circ}$ | $6.68^{\circ}$ |
| w/o deep convolution (6-layer conv.) | $4.59^{\circ}$ | $5.30^{\circ}$ | $12.53^{\circ}$ | $7.52^{\circ}$ |
| GazeTR-Hybrid ( $L=24$ ) | $3.96^{\circ}$ | $5.31^{\circ}$ | $10.73^{\circ}$ | $6.64^{\circ}$ |
| w/o self-attention | $3.98^{\circ}$ | $5.45^{\circ}$ | $11.07^{\circ}$ | $6.64^{\circ}$ |
| w/o deep convolution (6-layer conv.) | $4.62^{\circ}$ | $5.34^{\circ}$ | $12.55^{\circ}$ | $7.68^{\circ}$ |
| GazeTR-Hybrid ( $L=36$ ) | $3.97^{\circ}$ | $5.28^{\circ}$ | $10.64^{\circ}$ | $6.53^{\circ}$ |
| w/o self-attention | $4.01^{\circ}$ | $5.67^{\circ}$ | $11.53^{\circ}$ | $7.32^{\circ}$ |
| w/o deep convolution (6-layer conv.) | $4.57^{\circ}$ | $5.38^{\circ}$ | $12.51^{\circ}$ | $7.95^{\circ}$ |

## Liên quan
- [[Gaze Estimation Benchmark Results (MPIIGaze & Gaze360)]]
- [[L2CS-Net — Bảng số liệu (nguồn)]]
- [[GazeTR Benchmarks]]
- [[GazeTR Training & Evaluation]]
- [[Gaze Estimation Datasets]]
- [[iTracker]]
- [[Appearance-Based Gaze Estimation]]