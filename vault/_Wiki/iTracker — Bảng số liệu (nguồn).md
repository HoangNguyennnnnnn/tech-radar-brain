---
type: concept
tags:
- type/concept
- type/source-tables
sources:
- 2026-10-03_arxiv_160605814_Eye_Tracking_for_Everyone
updated: '2026-12-06'
status: draft
source_count: 1
summary: Bảng số liệu nguyên văn từ nguồn của iTracker.
aliases: []
---

# iTracker — Bảng số liệu (nguồn)

Bảng số liệu chép **nguyên văn** từ nguồn của [[iTracker]] (0 LLM — không qua tóm tắt, không mất số). Diễn giải nằm ở trang chính.

| | # People | Poses | Targets | Illum. | Images |
|---|---|---|---|---|---|
| [ 24 ] | 20 | 1 | 16 | 1 | videos |
| [ 40 ] | 20 | 19 | 2–9 | 1 | 1,236 |
| [ 31 ] | 56 | 5 | 21 | 1 | 5,880 |
| [ 25 ] | 16 | cont. | cont. | 2 | videos |
| [ 34 ] | 50 | 8+synth. | 160 | 1 | 64,000 |
| [ 43 ] | 15 | cont. | cont. | cont. | 213,659 |
| [ 13 ] | 51 | cont. | 35 | cont. | videos |
| Ours | 1474 | cont. | 13+cont. | cont. | 2,445,504 | 

| Model | Aug. | Mobile phone | Mobile phone | Tablet | Tablet |
|---|---|---|---|---|---|
| Model | Aug. | error | dot err. | error | dot err. |
| Baseline | tr $+$ te | 2.99 | 2.40 | 5.13 | 4.54 |
| iTracker | None | 2.04 | 1.62 | 3.32 | 2.82 |
| iTracker | te | 1.84 | 1.58 | 3.21 | 2.90 |
| iTracker | tr | 1.86 | 1.57 | 2.81 | 2.47 |
| iTracker | tr $+$ te | 1.77 | 1.53 | 2.83 | 2.53 |
| iTracker ∗ | tr $+$ te | 1.71 | 1.53 | 2.53 | 2.38 |
| iTracker (no eyes) | None | 2.11 | 1.72 | 3.40 | 2.93 |
| iTracker (no face) | None | 2.15 | 1.69 | 3.45 | 2.92 |
| iTracker (no fg.) | None | 2.23 | 1.81 | 3.90 | 3.36 | 

| Model | # calib. | Mobile phone | Mobile phone | Tablet | Tablet |
|---|---|---|---|---|---|
| Model | points | error | dot err. | error | dot err. |
| iTracker | 0 | 1.77 | 1.53 | 2.83 | 2.53 |
| iTracker | 4 | 1.92 | 1.71 | 4.41 | 4.11 |
| iTracker | 5 | 1.76 | 1.50 | 3.50 | 3.13 |
| iTracker | 9 | 1.64 | 1.33 | 3.04 | 2.59 |
| iTracker | 13 | 1.56 | 1.26 | 2.81 | 2.38 |
| iTracker* | 0 | 1.71 | 1.53 | 2.53 | 2.38 |
| iTracker* | 4 | 1.65 | 1.42 | 3.12 | 2.96 |
| iTracker* | 5 | 1.52 | 1.22 | 2.56 | 2.30 |
| iTracker* | 9 | 1.41 | 1.10 | 2.29 | 1.87 |
| iTracker* | 13 | 1.34 | 1.04 | 2.12 | 1.69 | 

| Method | Error | Description |
|---|---|---|
| Center | 7.54 | Simple baseline |
| TurkerGaze [ 41 ] | 4.77 | pixel features + SVR |
| TabletGaze | 4.04 | Our implementation of [ 13 ] |
| MPIIGaze [ 43 ] | 3.63 | CNN + head pose |
| TabletGaze [ 13 ] | 3.17 | Random forest $+$ mHoG |
| AlexNet [ 20 ] | 3.09 | eyes ( conv3 ) $+$ face ( fc6 ) $+$ fg. |
| iTracker (ours) | 2.58 | fc1 of iTracker + SVR |