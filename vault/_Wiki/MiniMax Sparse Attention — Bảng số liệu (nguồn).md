---
type: concept
tags:
- type/concept
- type/source-tables
sources:
- 2026-09-21_arxiv_260613392_MiniMax_Sparse_Attention
updated: '2026-12-06'
status: draft
source_count: 1
summary: Bảng số liệu nguyên văn từ nguồn của MiniMax Sparse Attention.
aliases: []
---

# MiniMax Sparse Attention — Bảng số liệu (nguồn)

Bảng số liệu chép **nguyên văn** từ nguồn của [[MiniMax Sparse Attention]] (0 LLM — không qua tóm tắt, không mất số). Diễn giải nằm ở trang chính.

| Seq. Len. $N$ | Blocks $B$ | $k$ | torch | TileLang | Ours | vs. torch | vs. TileLang |
|---|---|---|---|---|---|---|---|
| $128$ K | $1024$ | $16$ | $3970$ | $2864$ | $779$ | $5.1\times$ | $3.7\times$ |
| $128$ K | $2048$ | $32$ | $5378$ | $3630$ | $1991$ | $2.7\times$ | $1.8\times$ |
| $512$ K | $4096$ | $16$ | $33810$ | $17779$ | $7880$ | $4.3\times$ | $2.3\times$ |
| $512$ K | $8192$ | $32$ | $57659$ | $26100$ | $21326$ | $2.7\times$ | $1.2\times$ | 

| Benchmark | Block 32 | Block 64 | Block 128 |
|---|---|---|---|
| PPL $\downarrow$ | PPL $\downarrow$ | PPL $\downarrow$ | PPL $\downarrow$ |
| TAU2 | 1.176 | 1.176 | 1.176 |
| AgentCompany | 1.266 | 1.276 | 1.266 |
| HLE | 1.299 | 1.299 | 1.300 |
| SWE | 1.233 | 1.233 | 1.233 |
| Long-context retrieval | Long-context retrieval | Long-context retrieval | Long-context retrieval |
| RULER-8K | 72.5 | 72.8 | 73.8 |
| RULER-32K | 66.1 | 65.3 | 64.6 |

**Table 6 : Continued pre-training ablation of the [[MSA Index Branch|Index Branch]] value head. | Benchmark | With-value | No-value | |---|---|---| | General knowledge & reasoning | General knowledge & reasoning | General knowledge & reasoning | | MMLU | 66.4 | 67.3 | | MMLU-Pro | 39.0 | 39.1 | | BBH | 65.3 | 65.9 | | ARC Challenge | 82.2 | 82.4 | | Math | Math | Math | | GSM8K | 77.6 | 76.4 | | MathVista | 45.2 | 43.6**

| Benchmark | No Forced | Forced |
|---|---|---|
| General knowledge & reasoning | General knowledge & reasoning | General knowledge & reasoning |
| MMLU | 60.5 | 60.5 |
| MMLU-Pro | 32.5 | 33.4 |
| BBH | 58.2 | 58.2 |
| ARC Challenge | 78.1 | 77.9 |
| Math | Math | Math |
| GSM8K | 66.0 | 66.9 |
| MGSM | 35.8 | 36.3 |
| Code | Code | Code |
| EvalPlus | 54.0 | 53.6 |
| BigCodeBench | 35.6 | 35.7 |
| MultiPL-E MBPP P@10 | 80.1 | 79.5 |
| Image | Image | Image |
| ChartQA | 73.5 | 73.7 |
| MMMU | 43.6 | 42.9 |
| Video | Video | Video |
| VideoMMMU | 32.1 | 32.0 |
| PPL $\downarrow$ | PPL $\downarrow$ | PPL $\downarrow$ |
| TAU2 | 1.175 | 1.175 |
| AgentCompany | 1.268 | 1.266 |
| HLE | 1.301 | 1.300 |
| SWE | 1.235 | 1.233 |
| Long-context retrieval | Long-context retrieval | Long-context retrieval |
| RULER-8K | 71.6 | 71.7 |
| RULER-32K | 61.5 | 65.8 |

**Table 5 : Ablation of forced sink and local-window selection. Higher is better unless marked $\downarrow$ . | Benchmark | No Forced | Forced | |---|---|---| | General knowledge & reasoning | General knowledge & reasoning | General knowledge & reasoning | | MMLU | 60.5 | 60.5 | | MMLU-Pro | 32.5 | 33.4 | | BBH | 58.2 | 58.2 | | ARC Challenge | 78.1 | 77.9 | | Math | Math | Math | | GSM8K | 66.0 | 6**

| Benchmark | With-value | No-value |
|---|---|---|
| General knowledge & reasoning | General knowledge & reasoning | General knowledge & reasoning |
| MMLU | 66.4 | 67.3 |
| MMLU-Pro | 39.0 | 39.1 |
| BBH | 65.3 | 65.9 |
| ARC Challenge | 82.2 | 82.4 |
| Math | Math | Math |
| GSM8K | 77.6 | 76.4 |
| MathVista | 45.2 | 43.6 |
| MGSM | 48.4 | 47.6 |
| Code | Code | Code |
| HumanEval | 60.4 | 59.1 |
| EvalPlus | 57.7 | 58.7 |
| BigCodeBench | 46.0 | 44.0 |
| Image | Image | Image |
| AI2D | 69.3 | 70.4 |
| ChartQA | 75.3 | 74.9 |
| MMMU | 44.9 | 43.4 |
| OCRBench v2 | 53.2 | 53.9 |
| Video | Video | Video |
| MLVU | 42.4 | 43.9 |
| MMVU | 44.9 | 43.7 |
| PerceptionTest | 45.0 | 47.3 |
| Long-context retrieval | Long-context retrieval | Long-context retrieval |
| RULER-8K | 84.1 | 83.0 |
| RULER-32K | 79.7 | 80.4 |

## Liên quan
- [[Attention Sink in MSA]]
- [[MSA Benchmark Performance]]
- [[MSA Baseline & Pre-training Models]]
- [[MSA GPU Kernels & Acceleration]]
- [[AWQ (Activation-aware Weight Quantization) — Bảng số liệu (nguồn)]]