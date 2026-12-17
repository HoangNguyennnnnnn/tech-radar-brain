---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23060
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# From Undersampling to Latent Shifts: Characterizing Spatiotemporal Degradation Sensitivity of a Frozen V-JEPA Encoder in Accelerated Cardiac Cine MRI

> Nguồn: https://arxiv.org/abs/2612.23060 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23060v1 Announce Type: new 
Abstract: Cartesian k-space undersampling reduces cardiac cine magnetic resonance imaging (MRI) acquisition time but introduces aliasing and loss of spatial detail. This study investigates how physical measurement degradation propagates into learned spatiotemporal representations using a frozen Video Joint-Embedding Predictive Architecture (V-JEPA 2.1). Using fully sampled cardiac cine sequences from the Ohio State Cardiac MRI Raw Data (OCMR) dataset, we apply controlled undersampling across acceleration factors and magnetic field strengths. We develop a quantitative framework for latent-space displacement, spatial error localization, and image reconstruction using a lightweight Vision Transformer decoder. We introduce the Latent Degradation Scaling Model (LDSM), an empirical power-law formulation relating the fraction of k-space measurements removed to global latent displacement. Global latent shifts closely track within-scan image degradation (PSNR, SSIM, and NMSE), with consistent trends across sampling masks, temporal contexts, encoder architectures, and magnetic field strengths. Spatial analysis distinguishes global degradation sensitivity from localized reconstruction error detection. Linear probing demonstrates that error information remains accessible within frozen representations, although image-domain cues achieve comparable or stronger performance. Decoder experiments identify a reconstruction fidelity ceiling even under fully sampled conditions. Adaptation primarily mitigates intensity bias, achieving PSNR approaching the zero-filled baseline at high acceleration factors. These findings provide a quantitative foundation for representation-aware reconstruction and reliability assessment in accelerated MRI.
