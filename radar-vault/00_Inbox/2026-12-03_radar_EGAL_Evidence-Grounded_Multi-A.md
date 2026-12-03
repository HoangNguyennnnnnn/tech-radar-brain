---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03867
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# EGAL: Evidence-Grounded Multi-Agent Adversarial Learning at Inference Time for Research Ideation

> Nguồn: https://arxiv.org/abs/2612.03867 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03867v1 Announce Type: new 
Abstract: Large language models have shown promise in automating research ideation, yet their quality is fundamentally constrained by the frozen parametric knowledge encoded during pre-training. We introduce EGAL (Evidence-Grounded Adversarial Learning), an inference-time multi-agent framework that addresses this limitation by grounding every adversarial optimisation step in dynamically retrieved external evidence. An Optimizer agent converts identified weaknesses into targeted literature queries within the same inference call, injecting retrieved contrasting papers into each subsequent revision step. A Dual-Criterion Discriminator enforces convergence only when the revised idea both improves over the previous iteration and demonstrably addresses the retrieved evidence, preventing surface-quality plateaus from masking unresolved evidence gaps. Across 1,000 papers spanning five scientific domains and nine open-weight language models (7B-685B parameters), EGAL improves feasibility by 22-31% over a parametric adversarial baseline. Over the same baseline, the Evidence Engagement Rate rises from 21% to 68% and the share of ideas free of direct contradiction by the retrieved evidence from 71% to 91%, indicating that the refined ideas explicitly engage the retrieved literature rather than only improving surface fluency.
