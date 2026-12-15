---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17759
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Diagnosing and Mitigating Uneven Response-Space Recovery in Yeast Gene-Deletion Phenotype Prediction

> Nguồn: https://arxiv.org/abs/2612.17759 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17759v1 Announce Type: new 
Abstract: Predicting the condition-specific phenotypic effects of gene deletions in yeast is a central task in functional genomics for characterizing gene function and prioritizing unmeasured perturbations. However, these prediction tasks are commonly formulated as regression problems and optimized and evaluated using sample-averaged objectives and metrics. Such averaging can place greater emphasis on densely populated response regions while obscuring systematic prediction failures in sparsely observed but potentially informative portions of the response range. We study this problem across ten yeast phenotype datasets, multiple sequence-derived gene representations, and several predictive architectures, and find that favorable aggregate performance consistently coexists with substantially poorer recovery in few-shot response regions. We introduce Response-Space Error-Adaptive Reweighting (RSER), which allocates baseline optimization effort according to numerical response-space coverage and dynamically adapts regional weights using a smoothed response-conditioned residual profile. Across the evaluated datasets, predictive backbones, and sequence-derived representations, RSER consistently improves prediction in under-recovered few-shot response regions. We further show that these improvements extend to biologically meaningful sparse responses. Code is available at https://github.com/uta-smile/RSER
