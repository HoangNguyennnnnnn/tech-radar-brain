---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2605.04956
published: "Wed, 30 Dec 2026 00:00:00 -0500"
---

# KernelBenchX: A Comprehensive Benchmark for Evaluating LLM-Generated GPU Kernels

> Nguồn: https://arxiv.org/abs/2605.04956 · 📅 Wed, 30 Dec 2026 00:00:00 -0500

arXiv:2605.04956v3 Announce Type: replace 
Abstract: LLM-based Triton kernel generation has attracted significant interest, yet a fundamental empirical question remains unanswered: where does this capability break down, and why? We present KernelBenchX, a benchmark comprising 176 tasks across 15 categories for evaluating semantic correctness and hardware efficiency, and systematically compare five representative methods. Our results reveal that correctness varies substantially across task categories: 83.3% of Fusion tasks fail across all five methods, whereas 28 of 36 Math tasks are solved by at least one method. Iterative refinement improves Call success but does not consistently translate into better performance: across GEAK iterations, the Call rate increases from 43.8% to 53.4%, while average speedup drops from $1.26\times$ to $1.16\times$. Across methods, 35.0% of the 655 complete strict timings are slower than the PyTorch eager baseline. Quantization remains particularly challenging, with zero successes across 6 tasks despite non-trivial Call rates, suggesting persistent difficulties in modeling numerical precision and quantization semantics. These findings highlight three priorities for future kernel generation: handling global coordination across fused operations, explicitly modeling numerical precision, and incorporating hardware efficiency into the generation process. The code is available at https://github.com/BonnieW05/KernelBenchX
