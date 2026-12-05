---
type: concept
summary: Bảng số liệu nguyên văn từ nguồn của Recursive Language Models (RLM).
aliases: []
tags:
- type/concept
- type/source-tables
sources:
- 2026-11-30_arxiv_251224601_Recursive_Language_Models
updated: '2026-12-06'
status: draft
source_count: 1
---

# Recursive Language Models (RLM) — Bảng số liệu (nguồn)

Bảng số liệu chép **nguyên văn** từ nguồn của [[Recursive Language Models (RLM)]] (0 LLM — không qua tóm tắt, không mất số). Diễn giải nằm ở trang chính.

| Model | CodeQA | BrowseComp+ (1K) | OOLONG | OOLONG-Pairs |
|---|---|---|---|---|
| Task Length $N$ (tokens) | 23K-4.2M | 6M-11M | 131K | 32K |
| GPT-5 (with RLM sub-calls to GPT-5-mini) | GPT-5 (with RLM sub-calls to GPT-5-mini) | GPT-5 (with RLM sub-calls to GPT-5-mini) | GPT-5 (with RLM sub-calls to GPT-5-mini) | GPT-5 (with RLM sub-calls to GPT-5-mini) |
| Base Model | 24.0 ∗ ($0.13 $\pm$ $0.07) | 0.0 ∗ (N/A) $\pm$ (N/A) | 44.0 ($0.14 $\pm$ $0.02) | 0.1 ($0.16 $\pm$ $0.10) |
| CodeAct (+ BM25) | 22.0 ∗ ($0.06 $\pm$ $0.08) | 51.0 ($0.71 $\pm$ $1.20) | 38.0 ($0.61 $\pm$ $1.06) | 24.7 ($0.75 $\pm$ $0.43) |
| CodeAct (+ sub-calls) | 24.0 ∗ ($0.06 $\pm$ $0.08) | 0.0 ∗ (N/A) $\pm$ (N/A) | 40.0 ($0.85 $\pm$ $1.27) | 28.4 ($1.11 $\pm$ $0.62) |
| Compaction agent | 58.0 ($1.31 $\pm$ $1.46) | 70.5 ($0.57 $\pm$ $0.10) | 46.0 ($0.13 $\pm$ $0.01) | 0.1 ($0.13 $\pm$ $0.09) |
| OpenCode | 18.0 ∗ (N/A) $\pm$ (N/A) | 0.0 ∗ (N/A) $\pm$ (N/A) | 32.0 (N/A) $\pm$ (N/A) | 3.1 (N/A) $\pm$ (N/A) |
| OpenCode (+ context offloading) | 64.0 (N/A) $\pm$ (N/A) | 94.0 (N/A) $\pm$ (N/A) | 52.0 (N/A) $\pm$ (N/A) | 4.8 (N/A) $\pm$ (N/A) |
| RLM (recursion depth=0) | 58.0 ($0.18 $\pm$ $0.56) | 88.0 ($0.44 $\pm$ $0.90) | 36.0 ($0.37 $\pm$ $0.42) | 43.9 ($0.69 $\pm$ $1.16) |
| RLM (recursion depth=1) | 62.0 ($0.11 $\pm$ $0.10) | 91.3 ($0.99 $\pm$ $1.22) | 56.0 ($0.43 $\pm$ $0.85) | 58.0 ($0.33 $\pm$ $0.20) |
| RLM (recursion depth=2) | 66.0 ($0.15 $\pm$ $0.30) | 92.0 ($0.55 $\pm$ $0.69) | 56.5 ($1.10 $\pm$ $3.25) | 65.5 ($0.33 $\pm$ $0.44) |
| RLM (recursion depth=3) | 58.0 ($0.15 $\pm$ $0.27) | 92.0 ($0.51 $\pm$ $0.54) | 58.0 ($0.51 $\pm$ $0.54) | 76.0 ($0.39 $\pm$ $0.32) |
| Qwen3-Coder-480B-A35B | Qwen3-Coder-480B-A35B | Qwen3-Coder-480B-A35B | Qwen3-Coder-480B-A35B | Qwen3-Coder-480B-A35B |
| Base Model | 20.0 ∗ ($0.13 $\pm$ $0.08) | 0.0 ∗ (N/A) $\pm$ (N/A) | 36.0 ($0.06 $\pm$ $0.00) | 0.1 ($0.05 $\pm$ $0.01) |
| CodeAct (+ BM25) | 24.0 ∗ ($0.17 $\pm$ $0.08) | 12.7 ($0.39 $\pm$ $0.50) | 38.0 ($1.51 $\pm$ $1.09) | 0.3 ($1.54 $\pm$ $0.35) |
| CodeAct (+ sub-calls) | 26.0 ∗ ($0.28 $\pm$ $0.30) | 0.0 ∗ (N/A) $\pm$ (N/A) | 32.0 ($1.83 $\pm$ $1.14) | 0.1 ($1.49 $\pm$ $0.46) |
| Compaction agent | 50.0 ($1.26 $\pm$ $1.50) | 38.0 ($8.98 $\pm$ $2.12) | 44.1 ($0.15 $\pm$ $0.01) | 0.31 ($0.05 $\pm$ $0.00) |
| OpenCode | 12.0 ∗ (N/A) $\pm$ (N/A) | 0.0 ∗ (N/A) $\pm$ (N/A) | 36.0 (N/A) $\pm$ (N/A) | 0.0 (N/A) $\pm$ (N/A) |
| OpenCode (+ context offloading) | 40.0 (N/A) $\pm$ (N/A) | 58.0 (N/A) $\pm$ (N/A) | 24.0 (N/A) $\pm$ (N/A) | 2.1 (N/A) $\pm$ (N/A) |
| RLM (recursion depth=0) | 66.0 ($0.18 $\pm$ $0.58) | 46.0 ($0.82 $\pm$ $0.69) | 43.5 ($0.32 $\pm$ $0.13) | 17.3 ($1.77 $\pm$ $1.23) |
| RLM (recursion depth=1) | 56.0 ($0.92 $\pm$ $1.23) | 44.7 ($0.84 $\pm$ $0.63) | 48.0 ($0.61 $\pm$ $0.49) | 23.1 ($1.02 $\pm$ $0.52) |
| RLM (recursion depth=2) | 54.0 ($1.88 $\pm$ $3.30) | 68.0 ($1.05 $\pm$ $0.67) | 26.0 ($1.03 $\pm$ $1.65) | 19.0 ($1.61 $\pm$ $0.99) |
| RLM (recursion depth=3) | 44.0 ($1.65 $\pm$ $1.63) | 68.7 ($1.10 $\pm$ $0.80) | 32.0 ($0.80 $\pm$ $1.03) | 21.1 ($1.67 $\pm$ $1.21) |
| Claude Opus 4.1 | Claude Opus 4.1 | Claude Opus 4.1 | Claude Opus 4.1 | Claude Opus 4.1 |
| Claude Code | 12.0 ∗ ($2.03 $\pm$ $0.57) | 0.0 ∗ (N/A) $\pm$ (N/A) | 40.2 ($3.43 $\pm$ $1.60) | 0.1 ($6.75 $\pm$ $3.57) |
| Claude Code (+ context offloading) | 62.0 ($1.25 $\pm$ $0.54) | 84.0 ($2.03 $\pm$ $1.49) | 48.0 ($0.98 $\pm$ $0.55) | 6.5 ($2.99 $\pm$ $1.16) |