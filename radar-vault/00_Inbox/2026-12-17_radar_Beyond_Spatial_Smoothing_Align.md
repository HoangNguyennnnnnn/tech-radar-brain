---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23156
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Beyond Spatial Smoothing: Aligning Transcriptomic Heterogeneity for Gene Expression Prediction from Histopathology

> Nguồn: https://arxiv.org/abs/2612.23156 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23156v1 Announce Type: new 
Abstract: Predicting spatial gene expression from histopathology offers an accessible alternative to spatial transcriptomics, yet preserving transcriptomic heterogeneity remains challenging. Recent methods combine pathology foundation model (PFM) features with contextual modeling to improve expression prediction. However, pretrained features may underrepresent transcriptomic differences between spots, while aggregation of overlapping neighborhood context can further weaken these differences. We introduce FRECKLE, which integrates regionally pooled patch tokens with global CLS embeddings from a frozen PFM to capture fine-grained morphology. Before global contextual aggregation, a KL-divergence objective aligns inter-spot feature similarity distributions with targets derived from measured expression correlations, encouraging transcriptionally meaningful representations. Distance-aware global attention and a regression head then predict the spatial gene expression. Experiments on ST-Net, HER2ST, and SCC demonstrate state-of-the-art gene expression prediction and improved preservation of inter-spot transcriptomic heterogeneity. Experiments across multiple PFMs further support the applicability of FRECKLE beyond a single encoder. Our code is available at https://github.com/MAGIC-AI4Med/FRECKLE.
