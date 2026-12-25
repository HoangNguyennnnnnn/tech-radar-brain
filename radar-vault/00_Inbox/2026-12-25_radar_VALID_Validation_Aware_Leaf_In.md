---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.38122
published: "Thu, 24 Dec 2026 00:00:00 -0500"
---

# VALID: Validation Aware Leaf Influence-weighted Data Mixing for Physical AI Fine-tuning

> Nguồn: https://arxiv.org/abs/2612.38122 · 📅 Thu, 24 Dec 2026 00:00:00 -0500

arXiv:2612.38122v1 Announce Type: new 
Abstract: Physical AI foundation models need to be fine-tuned for deployment scenarios that may be underrepresented in training data. This can be done by data mixing, which adjusts sampling rates to improve validation performance. Existing methods reweight fixed sources, overlooking fine-grained operational diversity within each source. We propose VALID, Validation-Aware Leaf Influence-weighted Data mixing, which groups examples into scenario leaves based on operational scenario attributes such as road topology, traffic, lighting conditions, etc. These fine-grained units enable targeted mixing but create a sparse influence-estimation problem. VALID addresses this through a hierarchical Bayesian model that uses shared attributes to estimate influence of scenarios for deployment with fewer measurements, while a validation-anchored prior increases exposure to target-relevant leaves. Together, these components guide KL-regularized mirror descent to refine the training mixture under a limited influence-estimation budget. Across three fine-tuning tasks in robotic manipulation and autonomous driving, VALID improves validation performance by up to 46% over no mixing and generalizes across tasks.
