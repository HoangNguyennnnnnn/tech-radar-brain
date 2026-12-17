---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23633
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# TerraZoom-RAE: Arbitrary-Scale Super-Resolution of Sentinel-2 Imagery with Representation Autoencoders

> Nguồn: https://arxiv.org/abs/2612.23633 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23633v1 Announce Type: new 
Abstract: High-resolution remote-sensing imagery is essential for large-scale Earth monitoring, yet it remains scarce and costly to acquire. A natural alternative is to super-resolve widely available low-resolution imagery; however, existing methods typically operate at small, fixed upsampling ratios. Consequently, they offer limited scale flexibility and do not yield sharp images that align with human preferences. We present TerraZoom-RAE, a generative framework for high-fidelity super-resolution (SR) of Sentinel-2 imagery with continuous scale control. Given a low-resolution Sentinel-2 RGB image, our method generates high-resolution imagery at smoothly variable SR factors up to 29.5$\times$. Our approach trains a flow-matching model in the representation space of DINOv2, leveraging its strong pre-trained visual prior for large-factor image SR. We condition our model on physical ground scale and train with augmented data for continuous scale control. We evaluate on functional map of the world (fMoW-Sentinel), WorldStrat and GeoSR-Bench; at large and moderate factor SR, we outperform prior approaches on perceptual, semantic and distributional quality metrics, with FID 10.7 on 25-29.5$\times$ SR, compared to 35.4 for the next best method.
