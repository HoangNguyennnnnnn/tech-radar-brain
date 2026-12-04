---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2606.01400
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# LLM Benchmark Compression via Maximum Independent Set Prompt Selection on Proximity Graphs

> Nguồn: https://arxiv.org/abs/2606.01400 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2606.01400v2 Announce Type: replace 
Abstract: Evaluating LLMs on full benchmarks is expensive. Benchmark compression reduces this cost by selecting a smaller set of prompts, but its usefulness depends on preserving model rankings. We represent each benchmark as a prompt proximity graph, connecting prompts whose embeddings fall within a distance threshold. Maximum Independent Set (MIS) solvers select subsets with no connected pair. We evaluate four solvers, six embeddings, three distances, and six percentile thresholds across four benchmarks (GPQA, IFEval, MMLU-Pro, and Omni-MATH), covering 66 LLMs and 2{,}558 configurations. Reproducibility across solver seeds and agreement with the full ranking vary largely independently. Rankings across seeds achieve Kendall's $W \geq 0.90$ in 84.9\% of stochastic configurations (mean $W = 0.950 \pm 0.089$). Mild thresholds ($p_{10}$--$p_{20}$) remove 64--82\% of prompts while preserving rankings (Spearman's $\rho = 0.97$--$0.98$). More aggressive thresholds ($p_{80}$--$p_{95}$) yield lower agreement ($\rho = 0.67$--$0.81$). At mild compression, MIS has similar ranking fidelity to size-matched random sampling, with no average improvement. Without using category labels, MIS produces subsets that are more category-balanced than 92--99\% of size-matched random draws. Control analyses show that embedding proximity captures category and difficulty structure and is insufficient to establish prompt interchangeability. For reproducible, category-balanced subsets, we recommend ReduMIS with \texttt{qwen8b} embeddings, standardized Euclidean distance, and a $p_{20}$ threshold.
