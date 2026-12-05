---
type: concept
summary: Bảng số liệu nguyên văn từ nguồn của AWQ (Activation-aware Weight Quantization).
aliases: []
tags:
- type/concept
- type/source-tables
sources:
- 2026-09-20_arxiv_230600978_AWQ_Activation-aware_Weight_Qu
updated: '2026-12-06'
status: draft
source_count: 1
---

# AWQ (Activation-aware Weight Quantization) — Bảng số liệu (nguồn)

Bảng số liệu chép **nguyên văn** từ nguồn của [[AWQ (Activation-aware Weight Quantization)]] (0 LLM — không qua tóm tắt, không mất số). Diễn giải nằm ở trang chính.

| PPL $\downarrow$ | FP16 | RTN | FP16% (based on act.) | FP16% (based on act.) | FP16% (based on act.) | FP16% (based on W) | FP16% (based on W) | FP16% (based on W) | FP16% (random) | FP16% (random) | FP16% (random) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PPL $\downarrow$ | FP16 | (w3-g128) | 0.1% | 1% | 3% | 0.1% | 1% | 3% | 0.1% | 1% | 3% |
| OPT-1.3B | 14.62 | 119.00 | 25.03 | 16.91 | 16.68 | 108.71 | 98.55 | 98.08 | 119.76 | 109.38 | 61.49 |
| OPT-6.7B | 10.86 | 23.54 | 11.58 | 11.39 | 11.36 | 23.41 | 22.37 | 22.45 | 23.54 | 24.23 | 24.22 |
| OPT-13B | 10.13 | 46.04 | 10.51 | 10.43 | 10.42 | 46.07 | 48.96 | 54.49 | 44.87 | 42.00 | 39.71 | 

| OPT-6.7B | $s=1$ | $s=1.25$ | $s=1.5$ | $s=2$ | $s=4$ |
|---|---|---|---|---|---|
| proportion of $\Delta^{{}^{\prime}}\neq\Delta$ | 0% | 2.8% | 4.4% | 8.2% | 21.2% |
| average $\Delta^{{}^{\prime}}/\Delta$ | 1 | 1.005 | 1.013 | 1.038 | 1.213 |
| average $\frac{\Delta^{{}^{\prime}}}{\Delta}\cdot\frac{1}{s}$ | 1 | 0.804 | 0.676 | 0.519 | 0.303 |
| Wiki-2 PPL | 23.54 | 12.87 | 12.48 | 11.92 | 12.36 | 

| OPT (PPL $\downarrow$ ) | 1.3B | 2.7B | 6.7B | 13B | 30B |
|---|---|---|---|---|---|
| FP16 | 14.62 | 12.47 | 10.86 | 10.13 | 9.56 |
| RTN | 119.47 | 298.00 | 23.54 | 46.04 | 18.80 |
| 1% FP16 | 16.91 | 13.69 | 11.39 | 10.43 | 9.85 |
| $s=2$ | 18.63 | 14.94 | 11.92 | 10.80 | 10.32 |
| AWQ | 16.32 | 13.58 | 11.39 | 10.56 | 9.77 | 

| PPL $\downarrow$ | | Llama-2 | Llama-2 | Llama-2 | LLaMA | LLaMA | LLaMA | LLaMA |
|---|---|---|---|---|---|---|---|---|
| PPL $\downarrow$ | | 7B | 13B | 70B | 7B | 13B | 30B | 65B |
| FP16 | - | 5.47 | 4.88 | 3.32 | 5.68 | 5.09 | 4.10 | 3.53 |
| INT3 g128 | RTN | 6.66 | 5.52 | 3.98 | 7.01 | 5.88 | 4.88 | 4.24 |
| INT3 g128 | GPTQ | 6.43 | 5.48 | 3.88 | 8.81 | 5.66 | 4.88 | 4.17 |
| INT3 g128 | GPTQ-R | 6.42 | 5.41 | 3.86 | 6.53 | 5.64 | 4.74 | 4.21 |
| INT3 g128 | AWQ | 6.24 | 5.32 | 3.74 | 6.35 | 5.52 | 4.61 | 3.95 |
| INT4 g128 | RTN | 5.73 | 4.98 | 3.46 | 5.96 | 5.25 | 4.23 | 3.67 |
| INT4 g128 | GPTQ | 5.69 | 4.98 | 3.42 | 6.22 | 5.23 | 4.24 | 3.66 |
| INT4 g128 | GPTQ-R | 5.63 | 4.99 | 3.43 | 5.83 | 5.20 | 4.22 | 3.66 |
| INT4 g128 | AWQ | 5.60 | 4.97 | 3.41 | 5.78 | 5.19 | 4.21 | 3.62 | 
| Wikitext2 PPL $\downarrow$ | Mixtral-8x7B | Mistral-7B |
|---|---|---|
| FP16 | 5.94 | 4.14 |
| INT4-g128 | 6.05 | 4.30 |
| INT3-g128 | 6.52 | 4.83 | 

| COCO (CIDEr $\uparrow$ ) | COCO (CIDEr $\uparrow$ ) | 0-shot | 4-shot | 8-shot | 16-shot | 32-shot | $\Delta$ (32-shot) |
|---|---|---|---|---|---|---|---|
| FP16 | - | 63.73 | 72.18 | 76.95 | 79.74 | 81.70 | - |
| INT4 g128 | RTN | 60.24 | 68.07 | 72.46 | 74.09 | 77.13 | -4.57 |
| INT4 g128 | GPTQ | 59.72 | 67.68 | 72.53 | 74.98 | 74.98 | -6.72 |
| INT4 g128 | AWQ | 62.57 | 71.02 | 74.75 | 78.23 | 80.53 | -1.17 |
| INT3 g128 | RTN | 46.07 | 55.13 | 60.46 | 63.21 | 64.79 | -16.91 |
| INT3 g128 | GPTQ | 29.84 | 50.77 | 56.55 | 60.54 | 64.77 | -16.93 |
| INT3 g128 | AWQ | 56.33 | 64.73 | 68.79 | 72.86 | 74.47 | -7.23 | 
| Model (Accuracy $\uparrow$ ) | VQAv2 | GQA | VizWiz | SQA-I | VQA-T | POPE | MME | MMB | SEED | llava-bench | MM-Vet |
|---|---|---|---|---|---|---|---|---|---|---|---|
| VILA-7B | 80.3 | 63.1 | 59.6 | 68.0 | 62.6 | 86.3 | 1489.4 | 69.8 | 61.7 | 75.2 | 35.1 |
| VILA-7B-AWQ | 80.1 | 63.0 | 57.8 | 68.0 | 61.9 | 85.3 | 1486.3 | 68.8 | 61.3 | 75.8 | 35.9 |
| VILA-13B | 80.5 | 63.6 | 63.1 | 70.5 | 64.0 | 86.3 | 1553.6 | 73.8 | 62.8 | 78.3 | 42.6 |
| VILA-13B-AWQ | 80.4 | 63.6 | 63.0 | 71.2 | 63.5 | 87.0 | 1552.9 | 73.6 | 62.2 | 77.6 | 42.0 | 

| MBPP (7B) | pass@1 | pass@10 |
|---|---|---|
| FP16 | 38.53 | 49.77 |
| RTN | 37.51 | 48.49 |
| GPTQ | 31.97 | 44.75 |
| AWQ | 40.64 | 49.25 |

**Table 8: INT4-g128 quantization results of CodeLlama-7b-Instruct-hf on MBPP dataset and Llama-2 (7B/13B/70B) on GSM8K dataset. AWQ outperforms existing methods on programming and math datasets, demonstrating the generability to different scenarios and evaluation settings. Notably, AWQ under the INT4-g128 configuration demonstrates comparable performance to the original FP16 model across both datas**

| GSM8K | 7B | 13B | 70B |
|---|---|---|---|
| FP16 | 13.87 | 26.16 | 56.41 |
| RTN | 11.07 | 21.23 | 53.98 |
| GPTQ | 12.13 | 24.26 | 56.03 |
| AWQ | 13.57 | 25.25 | 56.40 |

**Table 8: INT4-g128 quantization results of CodeLlama-7b-Instruct-hf on MBPP dataset and Llama-2 (7B/13B/70B) on GSM8K dataset. AWQ outperforms existing methods on programming and math datasets, demonstrating the generability to different scenarios and evaluation settings. Notably, AWQ under the INT4-g128 configuration demonstrates comparable performance to the original FP16 model across both datas**

| OPT (Wiki PPL $\downarrow$ ) | 1.3B | 2.7B | 6.7B | 13B | 30B |
|---|---|---|---|---|---|
| FP16 | 14.62 | 12.47 | 10.86 | 10.13 | 9.56 |
| RTN | 10476 | 193210 | 7622 | 17564 | 8170 |
| GPTQ | 46.67 | 28.15 | 16.65 | 16.74 | 11.75 |
| AWQ +GPTQ | 35.71 | 25.70 | 15.71 | 13.25 | 11.38 | 

| Model (Throughput $\uparrow$ ) | Precision | A100 | 4090 | Orin |
|---|---|---|---|---|
| VILA-7B | FP16 | 81.6 | 58.5 | 11.5 |
| VILA-7B-AWQ | W4A16 | 155.3 | 168.1 | 35.6 |
| VILA-13B | FP16 | 48.5 | OOM | 6.1 |
| VILA-13B-AWQ | W4A16 | 102.1 | 99.0 | 17.5 |