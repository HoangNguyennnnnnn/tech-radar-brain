---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30071
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Attribution Without Action: Why Gradient-Based Data Curation Fails for Cross-Protein Fitness Prediction

> Nguồn: https://arxiv.org/abs/2612.30071 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30071v1 Announce Type: new 
Abstract: Data curation has improved model training in natural language processing and vision, and gradient-based data attribution offers a principled way to identify training examples that help or hurt a target prediction. We test one specific instance of this premise for cross-protein variant-effect prediction from deep mutational scanning (DMS) data: ranking source proteins by the sign of their aggregate TRAK output attribution and discarding the negatively attributed ones. We fine-tune ESM-2 to predict fitness effects for held-out proteins, reaching a cross-protein macro Spearman correlation of 0.470. Because computing TRAK attribution for the full-fine-tuned model is prohibitively expensive, we use a LoRA-fine-tuned ESM-2 model as an attribution surrogate and use its scores to construct global and target-specific curation recipes. The recipes do not help: the global recipe matches but does not exceed the full-data baseline (0.470 $\pm$ 0.005 across seeds), though it outperforms size-matched random removal (0.460 $\pm$ 0.003), while matched target-specific recipes change macro Spearman by -0.002 to -0.015.
