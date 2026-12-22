---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29929
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Learning Beyond the Endpoints: Benchmarking and Learning Transition-State-Informed Reaction Representations

> Nguồn: https://arxiv.org/abs/2612.29929 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29929v1 Announce Type: new 
Abstract: Representation learning is central to machine learning for chemistry, yet learning from reactant and product structures alone leaves information about the intervening transformation underexplored. We investigate how much transition-state (TS) information benefits reaction representations and how these benefits can be used when only reactant and product structures are externally supplied at deployment. We introduce Transition-State-Informed Representation Learning (TSIRL), a benchmark and learning framework for measuring the direct predictive value of reference TS structures and evaluating two endpoint-conditioned deployment strategies. The benchmark comprises four audited reaction datasets with aligned reactant, product, and TS structures, fixed partitions, and five evaluation metrics for reaction barrier prediction. We examine two ways to reuse a shared molecular encoder trained on reactants, products, and reference TS structures with barrier supervision. Encoder transfer adapts the encoder within an RP predictor; generated-TS prediction uses an existing generator to supply the TS input to the frozen RPTS predictor. Across four datasets and six encoders, direct TS access and encoder transfer both reduce mean MAE, although transfer gains are smaller and their statistical support varies. On the Grambow grouped-random and unseen-family test splits, both React-OT and TS-DFM yield lower mean MAE than encoder transfer for all six encoders. The two strategies provide different ways to exploit TS-informed learning under endpoint-conditioned deployment.
