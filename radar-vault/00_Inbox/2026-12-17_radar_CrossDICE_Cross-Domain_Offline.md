---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23656
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# CrossDICE: Cross-Domain Offline Reinforcement Learning via Stationary Distribution Correction Estimation

> Nguồn: https://arxiv.org/abs/2612.23656 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23656v1 Announce Type: new 
Abstract: Cross-domain offline reinforcement learning (RL) improves policy learning in a data-limited target domain by leveraging offline data from a source domain with different transition dynamics. However, directly combining data from the two domains can introduce biased Bellman updates and lead to negative transfer. Existing methods typically address this through reward modification, and source-data filtering, but these correction mechanisms are often designed separately from the underlying offline RL objective. In contrast, we propose CrossDICE, a principled formulation that derives reward, data corrections directly from the target-domain offline RL objective. We first formulate CrossDICE as an optimization over stateaction visitation distributions under Bellman flow constraints, then derive an equivalent dual formulation. This reformulation has several benefits (a) it allows in-sample value-learning objective over source and target datasets; (b) it introduces closed-form reward corrections for source-target visitation mismatch, and transition-density-ratio weights that correct source-domain Bellman backups toward their target-domain counterpart. Thus, CrossDICE derives soft corrections directly aligned with the target-domain objective, rather than decoupled penalties or hard filtering. Extensive experiments across a broad range of cross-domain benchmarks demonstrate that CrossDICE outperforms state-of-the-art methods.
