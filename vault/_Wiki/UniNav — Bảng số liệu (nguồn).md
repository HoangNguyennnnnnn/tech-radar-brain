---
type: concept
summary: Bảng số liệu nguyên văn từ nguồn của UniNav.
aliases: []
tags:
- type/concept
- type/source-tables
sources:
- 2026-10-04_arxiv_260803244_UniNav_A_Unified_World-Action_
updated: '2026-12-06'
status: draft
source_count: 1
---

# UniNav — Bảng số liệu (nguồn)

Bảng số liệu chép **nguyên văn** từ nguồn của [[UniNav]] (0 LLM — không qua tóm tắt, không mất số). Diễn giải nằm ở trang chính.

| Method | RECON | RECON | SACSoN | SACSoN | GO Stanford | GO Stanford | SCAND | SCAND | Avg. | Avg. |
|---|---|---|---|---|---|---|---|---|---|---|
| Method | ATE $\downarrow$ | RPE $\downarrow$ | ATE $\downarrow$ | RPE $\downarrow$ | ATE $\downarrow$ | RPE $\downarrow$ | ATE $\downarrow$ | RPE $\downarrow$ | ATE $\downarrow$ | RPE $\downarrow$ |
| Action Only | Action Only | Action Only | Action Only | Action Only | Action Only | Action Only | Action Only | Action Only | Action Only | Action Only |
| ViNT ( Shah et al. 2023b ) | 0.659 | 0.215 | 0.616 | 0.169 | 0.854 | 0.110 | 0.507 | 0.286 | 0.659 | 0.195 |
| NoMaD ( Sridhar et al. 2024 ) | 1.220 | 0.262 | 1.274 | 0.286 | 1.158 | 0.133 | 1.025 | 0.345 | 1.169 | 0.257 |
| NavDP ( Cai et al. 2025 ) | 0.952 | 0.259 | 0.738 | 0.439 | 0.840 | 0.242 | 0.649 | 0.413 | 0.795 | 0.338 |
| FlowNav ( Gode et al. 2025 ) | 1.021 | 0.351 | 1.091 | 0.435 | 1.058 | 0.141 | 0.950 | 0.527 | 1.030 | 0.364 |
| World Model | World Model | World Model | World Model | World Model | World Model | World Model | World Model | World Model | World Model | World Model |
| NWM ( Bar et al. 2025 ) | 0.326 | 0.115 | 0.653 | 0.325 | 0.895 | 0.120 | 0.497 | 0.258 | 0.593 | 0.205 |
| UniNav-Fast (Ours) | 0.316 | 0.122 | 0.490 | 0.166 | 0.687 | 0.103 | 0.474 | 0.250 | 0.492 | 0.160 |
| UniNav-Full (Ours) | 0.314 | 0.121 | 0.464 | 0.156 | 0.722 | 0.110 | 0.463 | 0.231 | 0.491 | 0.155 |

| Model | Steps | ATE $\downarrow$ | RPE $\downarrow$ | Latency (s) $\downarrow$ | NFE |
|---|---|---|---|---|---|
| ViNT | – | 0.659 | 0.215 | 0.015 | 1 |
| NoMaD | 10 | 1.220 | 0.262 | 0.051 | 10 |
| FlowNav | 10 | 1.021 | 0.351 | 0.058 | 10 |
| NWM | 50 | 0.326 | 0.115 | $\sim$ 900 | 12,000 |
| UniNav-Full | 1 | 0.312 | 0.121 | 0.192 | 1 |
| UniNav-Full | 2 | 0.314 | 0.121 | 0.389 | 2 |
| UniNav-Full | 5 | 0.310 | 0.105 | 0.810 | 5 |
| UniNav-Full | 10 | 0.308 | 0.099 | 1.815 | 10 |
| UniNav-Full | 20 | 0.299 | 0.097 | 3.353 | 20 |
| UniNav-Full | 50 | 0.312 | 0.103 | 6.112 | 50 |
| UniNav-Fast | 1 | 0.318 | 0.123 | 0.109 | 1 |
| UniNav-Fast | 2 | 0.316 | 0.122 | 0.212 | 2 |
| UniNav-Fast | 5 | 0.312 | 0.120 | 0.535 | 5 |
| UniNav-Fast | 10 | 0.300 | 0.105 | 1.040 | 10 |
| UniNav-Fast | 20 | 0.313 | 0.103 | 2.110 | 20 |
| UniNav-Fast | 50 | 0.331 | 0.107 | 5.360 | 50 |