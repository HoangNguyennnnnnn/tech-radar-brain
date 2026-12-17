---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.26457
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# Hierarchical Semantic Distribution Adaptation for Cross-National Survey Response Prediction

> Nguồn: https://arxiv.org/abs/2612.26457 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.26457v1 Announce Type: new 
Abstract: Large-scale value surveys inform research and policy but are costly and time-intensive. Advances in large language models (LLMs) enable efficient automatic prediction of group-level response distributions for preliminary testing. Prior work explores prompting and fine-tuning language models for simulation, yet rarely exploits the hierarchical semantic structure of options as an optimization signal for more accurate predictions. To investigate this signal, we introduce the Semantic Coarse-to-Fine Framework (SemC2F) for cross-national survey distribution prediction. SemC2F first adaptively groups related options to construct their semantic structure, and then applies two-stage optimization to sequentially learn high-order semantics and finer within-group differences. Across five models on World Values Survey Wave~7 (63 countries), SemC2F achieves the best overall distributional alignment, improving one minus Jensen--Shannon distance (1-JSD) by 3%--10% and reducing Earth Mover's Distance (EMD) by 2%--20% on average over baselines. Protocol analyses further show that full-parameter-to-Low-Rank Adaptation (LoRA) training best balances efficiency and alignment, while pairing coarse-stage JSD with fine-stage Kullback--Leibler divergence yields the optimal loss configuration. Although unseen questions remain challenging, SemC2F offers a practical and cost-effective auxiliary tool for cross-national survey response estimation.
