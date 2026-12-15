---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17666
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# A Neural Network-based Framework for Non-convex Multistage Stochastic Optimization

> Nguồn: https://arxiv.org/abs/2612.17666 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17666v1 Announce Type: new 
Abstract: Many sequential decision problems, such as energy system operation and inventory management, are modeled as multistage stochastic optimization (MSSO) problems. Standard solution methods have limitations: the extensive form (EF) grows exponentially with the number of stages and scenarios, and stochastic dual dynamic programming (SDDP) relies on convexity and does not apply directly to non-convex problems. This paper proposes Multistage Stochastic Neural Networks Programming (MSNNP), a learning-based optimization framework that combines neural networks with mathematical programming. Following the approximate dynamic programming principle, MSNNP trains stage-specific neural networks to approximate cost-to-go functions, and embeds the trained networks as constraints in the stagewise subproblems. The networks are trained offline once and reused across horizons and scenario sets. We further adapt an error-propagation bound showing that the approximation error at each stage is bounded by the sum of downstream stagewise Bellman residuals. This result implies conditional uniform convergence of the learned functions and motivates a progressive stagewise fine-tuning procedure that reduces error accumulation. Experiments on resource allocation, inventory management, and hydrothermal generation problems compare MSNNP with the EF and SDDP. For convex instances, MSNNP obtains objective values within 0.14% of both benchmarks while maintaining tractable solution times. For non-convex instances with up to 36 stages, MSNNP generates solutions in under 500 seconds. In these instances, standard SDDP does not apply directly, and the EF cannot be constructed for large instances with the available computational resources. These results indicate that MSNNP supports constrained sequential decision-making in large-scale and non-convex settings.
