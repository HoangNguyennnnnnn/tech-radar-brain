---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23164
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Variational Autoencoder-Based Latent Space Alignment for Weakly Supervised Domain Adaptation in Chest X-Ray Classification

> Nguồn: https://arxiv.org/abs/2612.23164 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23164v1 Announce Type: new 
Abstract: Deep learning has significantly advanced Computer-Aided Diagnosis (CAD), particularly in chest X-Ray analysis, achieving high accuracy; however, domain shift remains a key limitation, as distribution discrepancies between training and target data degrade performance (e.g., a model trained on data from one hospital often fails to generalize to another due to differences in acquisition protocols, equipment, and patient populations). Conventional domain adaptation strategies (e.g., transfer learning) are constrained by the high computational cost of model retraining, dependence on labeled target data, and catastrophic forgetting. This paper proposes a weakly supervised domain adaptation framework based on latent space alignment, employing a Variational Autoencoder (VAE) on compact feature embeddings extracted from a source-trained model. Class centroids are used as prototypes to guide target embeddings via a center loss, reducing intra-class variance and inter-domain discrepancy. Operating in a low-dimensional latent space reduces computational overhead compared to image-level adaptation or full retraining. Cross-dataset experiments on the Kermany and RSNA chest X-Ray datasets demonstrate performance recovery up to ~92%, while requiring only 20%-40% labeled target data and avoiding full model retraining, resulting in reduced computational cost and annotation effort.
