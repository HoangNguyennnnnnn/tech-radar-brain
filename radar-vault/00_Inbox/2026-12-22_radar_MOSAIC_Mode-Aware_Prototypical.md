---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29621
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# MOSAIC: Mode-Aware Prototypical NeuroSymbolic AI for Concept Learning

> Nguồn: https://arxiv.org/abs/2612.29621 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29621v1 Announce Type: new 
Abstract: NeuroSymbolic (NeSy) predictors need disentangled concepts to generalise robustly, yet under knowledge supervision alone they are prone to reasoning shortcuts (RSs): concept mappings that satisfy the knowledge with unintended semantics. Prototypical NeSy predictors mitigate RSs with minimal concept annotations, but ground each concept with a single prototype, which is limiting when a concept has several realisations, or modes, unknown a priori. We formalise a NeSy data-generation process with multiple latent modes per concept and propose Mode-Aware PrOtotypical NeuroSymbolic AI for Concept Learning (MOSAIC), which discovers anonymous modes from concept-level annotations alone using infinite mixtures and couples them with any NeSy reasoner. We derive its embedding update and prove that optimal mode-aware predictors ground the concepts and recover their modes up to a permutation, that query-to-prototype distances identify these predictors up to Euclidean transformations, and that mode-blind predictors instead remain mode-entangled even under full concept supervision. Empirically, MOSAIC improves concept grounding over existing RS mitigation strategies on the new Omniglot-EvenOdd benchmark and on the real-world, high-stakes autonomous driving BDD-OIA task.
