---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17821
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Learning Controllable Trade-offs in Language Models

> Nguồn: https://arxiv.org/abs/2612.17821 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17821v1 Announce Type: new 
Abstract: Successful deployment of language models requires balancing competing objectives, such as accuracy and cost, according to user preferences. A natural approach is to use reinforcement learning with a linear combination of rewards, each encoding a desired behavior. In practice, however, this approach can cause models to neglect entire objectives or fail to respond to changes in preference weights. We trace this failure to the incentives induced by the optimization dynamics: linear reward objectives provide no additional incentive to improve an objective as it falls behind. We show that concave power utilities uniquely induce stable, scale-invariant balances within a class of separable objectives. This characterization leads to PowerRL, a family of reinforcement learning methods that adaptively emphasize underperforming objectives through a simple modification of advantage computation. PowerRL supports both binary and continuous rewards and enables a single model to learn multiple preferences in one training run. Across reasoning effort control, code debugging, and agentic search, PowerRL achieves better trade-offs, as measured by Pareto hypervolume, than both general-purpose and task-specific methods on all seven application benchmarks.
