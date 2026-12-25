---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2606.07631
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# Trait-space Monitoring for Emergent Misalignment During Supervised Finetuning

> Nguồn: https://arxiv.org/abs/2606.07631 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2606.07631v3 Announce Type: replace 
Abstract: Emergent misalignment (EM) occurs when narrow finetuning induces dangerous behavior outside the finetuning task. Detecting this shift through repeated behavioral evaluation is costly, motivating our checkpoint-level monitoring from internal representations. We define a fixed coordinate system from seven alignment-relevant activation directions and use it to track representational drift during LoRA finetuning of four open-source 7-9B language models. Finetuning drift in this space exhibits a dominant axis that explains 78.6% of variance and remains stable across datasets, extraction choices, and parameter-update capacities. Across 468 checkpoints from three EM-relevant held-out datasets, the resulting monitors attain 1.8% FNR, 2.0% FPR, and 0.989 AUROC, outperforming semantic, random, PCA, and SAE feature baselines. A matched benign-dangerous control shows that substantial representational drift can also occur under benign finetuning, while changes across the 7D profile still distinguish dangerous from benign runs. Experiments on two distinct EM datasets reveal that the underlying drift geometry generalizes, although detection accuracy varies. Stress tests across larger models, full finetuning, longer training horizons, and misaligned starting states show that the signal can persist across shifts in training configuration. Trait-space monitoring is thus an efficient white-box complement to EM behavioral evaluation during supervised finetuning.
