---
type: concept
summary: Bảng số liệu nguyên văn từ nguồn của Hermes 3 (LLM).
aliases: []
tags:
- type/concept
- type/source-tables
sources:
- 2026-09-23_arxiv_240811857_Hermes_3_Technical_Report
updated: '2026-12-06'
status: draft
source_count: 1
---

# Hermes 3 (LLM) — Bảng số liệu (nguồn)

Bảng số liệu chép **nguyên văn** từ nguồn của [[Hermes 3 (LLM)]] (0 LLM — không qua tóm tắt, không mất số). Diễn giải nằm ở trang chính.

| Metric (Norm score) | Epoch 1 | Epoch 2 | Epoch 3 | Epoch 4 |
|---|---|---|---|---|
| GPT4All | 76.85 (100) | 76.70 (95) | 76.59 (91) | 73.63 (0) |
| arc_challenge | 66.21 | 65.10 | 65.53 | 60.67 |
| arc_easy | 85.14 | 84.39 | 82.95 | 79.59 |
| boolq | 87.55 | 88.29 | 88.04 | 88.87 |
| hellaswag | 85.35 | 85.82 | 85.99 | 83.80 |
| openbookqa | 49.00 | 49.20 | 49.40 | 46.20 |
| piqa | 84.87 | 84.87 | 84.44 | 82.37 |
| winogrande | 76.85 | 79.24 | 79.79 | 74.03 |
| AGIEval | 54.21 (10) | 56.10 (100) | 55.99 (94) | 54.00 (0) |
| aqua_rat | 33.07 | 33.86 | 30.31 | 29.53 |
| logiqa_en | 49.00 | 48.85 | 49.62 | 48.08 |
| lsat_ar | 23.48 | 24.35 | 22.17 | 26.96 |
| lsat_lr | 67.25 | 72.16 | 73.53 | 68.04 |
| lsat_rc | 74.72 | 77.32 | 77.32 | 75.84 |
| sat_en | 87.38 | 87.38 | 87.38 | 82.52 |
| sat_en_without | 51.82 | 55.83 | 55.83 | 52.43 |
| sat_math | 45.91 | 49.09 | 51.82 | 48.64 |
| IFEval | 76.52 (0) | 78.92 (23) | 81.33 (47) | 86.61 (100) |
| MT-Bench | 8.37 (0) | 8.59 (35) | 8.99 (100) | 8.67 (48) |
| Turn 1 | 8.86 | 8.88 | 9.21 | 9.03 |
| Turn 2 | 7.88 | 8.30 | 8.76 | 8.31 |
| Total Score | 27.50 | 63.65 | 83.89 | 37.09 | 

| Model | GPT4All | AGIEval | Big Bench | TruthfulQA | IFEval | MT-Bench |
|---|---|---|---|---|---|---|
| SFT | 72.03 | 40.17 | 44.57 | 56.43 | 66.17 | 8.18 |
| SFT+DPO | 72.30 | 41.26 | 43.04 | 58.69 | 66.70 | 8.27 | 

| Metric | Hermes 3 / 405B | Llama 3.1 / Instruct 405B | Hermes 3 / 70B | Llama 3.1 / Instruct 70B | Hermes 3 / 8B | Llama 3.1 / Instruct 8B |
|---|---|---|---|---|---|---|
| AGIEval / 0-shot | 61.84 | 58.60 | 56.18 | 48.26 | 41.26 | 40.49 |
| ARC-C / 0-shot | 69.45 | 66.04 | 65.53 | 63.40 | 58.11 | 55.12 |
| ARC-E / 0-shot | 86.24 | 85.40 | 82.95 | 83.67 | 80.05 | 79.71 |
| BoolQ / 0-shot | 88.93 | 89.52 | 88.04 | 87.76 | 84.95 | 84.01 |
| BBH / 3-shot | 75.37 | 76.25 | 67.82 | 69.24 | 52.94 | 48.83 |
| GPQA / 0-shot | 44.84 | 42.66 | 37.67 | 40.09 | 29.36 | 30.62 |
| Hellaswag / 10-shot | 90.19 | 88.34 | 88.19 | 86.42 | 82.83 | 80.01 |
| IFEval / Strict | 84.87 | 87.09 | 81.21 | 87.25 | 62.25 | 80.15 |
| MATH Lvl 5 / 4-shot | 30.85 | 35.98 | 20.80 | 29.24 | 7.48 | 8.91 |
| MMLU / 5-shot | 85.02 | 86.14 | 79.09 | 82.27 | 64.79 | 68.05 |
| MMLU-PRO / 5-shot | 54.14 | 63.51 | 47.24 | 52.94 | 32.08 | 35.77 |
| MT-Bench / Avg. | 8.93 | 9.17 | 8.99 | 8.93 | 8.27 | 8.39 |
| MuSR / 0-shot | 48.26 | 47.58 | 50.67 | 47.08 | 43.52 | 38.23 |
| OpenbookQA / 0-shot | 48.80 | 48.60 | 49.40 | 47.20 | 47.80 | 43.20 |
| PiQA / 0-shot | 85.96 | 84.93 | 84.44 | 83.73 | 80.25 | 81.01 |
| TruthfulQA / MC2 0-shot | 65.57 | 64.83 | 63.29 | 59.91 | 58.69 | 53.99 |
| Winogrande / 5-shot | 86.27 | 86.82 | 83.19 | 85.00 | 77.74 | 77.90 |