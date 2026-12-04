---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03213
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Alignment-Gated Cross-View Learning for Reference-Guided Skill Assessment

> Nguồn: https://arxiv.org/abs/2612.03213 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03213v1 Announce Type: new 
Abstract: Reference-guided skill assessment compares learner executions with expert demonstrations to provide feedback for embodied systems. Existing methods lack explicit stage-level correspondence across the ego-exo viewpoint gap. Our empirical analysis links prediction errors to temporal and viewpoint mismatches, suggesting reliance on timing or camera artifacts. We propose Follow the Pro (FtP), a feature-level framework coupling procedural alignment with alignment-gated cross-view learning. Assuming coarse stage progression despite variations in execution pace, FtP discovers latent stages from exocentric demonstrations and estimates soft stage-to-clip posteriors for egocentric executions under a weak stage-order prior. These posteriors support stage-aligned comparison and gate contrastive learning, enforcing cross-view invariance only between confidently matched stages. Experiments on EgoExoLearn and EgoExo-Fitness show relative gains of 3.04%-16.18% over the strongest baselines under matched settings. Stratified analyses indicate substantially weaker associations between temporal/viewpoint bias proxies and FtP errors.
