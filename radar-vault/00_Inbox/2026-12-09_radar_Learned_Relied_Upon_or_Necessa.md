---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2607.25387
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Learned, Relied Upon, or Necessary? Separating Checkpoint Dependence from Task-Level Value in Sheaf Graph Neural Networks

> Nguồn: https://arxiv.org/abs/2607.25387 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2607.25387v4 Announce Type: replace 
Abstract: Sheaf neural networks learn edge-conditioned restriction maps so a node transforms features differently for each neighbor, yet fixing every map to the identity remains competitive on heterophilous benchmarks. We hypothesize that a trained network relies heavily on learned maps at a fixed checkpoint even when simpler map rules match or beat it after retraining. A fixed linear readout illustrates how maps can change while predictions stay fixed. In a rotated-frame Gaussian model, refitting the readout recovers class signal after map removal. These examples motivate separate tests of what training updates (Learned), what a fixed checkpoint depends on (Relied Upon), and whether native edge-conditioned full matrices outperform the tested retrained alternatives (Necessary). To test these three properties on real graphs, we introduce Learned-Relied-Necessary Evaluation (LRN-Evaluation), pairing map-weight movement tracking and frozen-checkpoint interventions with matched retraining across seven fixed, capacity-matched, layer-shared, and reassigned controls. Across five heterophilous node-classification benchmarks, shuffling maps lowers test scores at every full Deep Neural Sheaf Diffusion checkpoint. After matched retraining, reshuffling maps each forward pass gives mean scores within $.003$ of Full on three tasks. On Minesweeper, sharing one learned map pair per layer raises AUROC from $.9347$ to $.9482$, while on Roman-Empire the full model beats all seven controls. We recommend testing all three stages on the target task before choosing between shared and edge-conditioned maps.
