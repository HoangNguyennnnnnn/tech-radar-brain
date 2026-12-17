---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.25724
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# PACE: Planning-aware curvature regularization with exemptions for long-horizon planning

> Nguồn: https://arxiv.org/abs/2612.25724 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.25724v1 Announce Type: new 
Abstract: Long-horizon planning requires large language model (LLM) agents to sustain interdependent decisions while revising plans when new information reveals a conflict. However, next-token prediction is not designed specifically for planning and does not directly target how representations evolve across successive planning decisions. Repeated turns in representation trajectories may disrupt coherent planning, but necessary plan revisions can also produce large directional changes. To reduce unnecessary turns while preserving necessary adjustments, we propose Planning-Aware Curvature Regularization with Exemptions (PACE). PACE penalizes directional changes across three consecutive action representations and selectively relaxes the penalty to accommodate plan revisions. During curvature-guided planning imitation, hidden-state changes and prediction uncertainty jointly soften the penalty at potential planning transitions. During feedback-guided planning refinement, a process reward model assesses planning-action quality, and large turns associated with high-quality actions are exempted from the curvature penalty. On DeepPlanning's Shopping and Travel tasks, PACE achieves an average task success rate of 60.00\% using a 27B-parameter backbone, the highest among the compared systems, including leading closed-source models and much larger open-weight models. Ablation studies show that curvature regularization and selective exemptions both improve task success. Selected trajectory analyses further illustrate more coherent progression while retaining local turns during plan revisions. These results show that jointly encouraging representation continuity and preserving necessary turns can improve long-horizon planning.
