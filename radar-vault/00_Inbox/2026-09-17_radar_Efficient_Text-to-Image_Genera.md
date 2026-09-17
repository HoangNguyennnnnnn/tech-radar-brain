---
type: rss-capture
created: 2026-09-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2609.16572
published: "Wed, 16 Sep 2026 00:00:00 -0400"
---

# Efficient Text-to-Image Generation: An Adaptive Step Schedule Controller for Diffusion Models

> Nguồn: https://arxiv.org/abs/2609.16572 · 📅 Wed, 16 Sep 2026 00:00:00 -0400

arXiv:2609.16572v1 Announce Type: new 
Abstract: Text-to-image diffusion models often use a fixed number of denoising steps, balancing time costs and image quality. However, the optimal number of steps depends on the complexity of the input text prompt. We propose an adaptive diffusion controller that dynamically adjusts the number of steps to generate high-quality images efficiently, without additional model training. By leveraging a mixture of step schedules with varying step sizes and evaluating the error term discrepancy at each timestep, our method transitions between schedules to optimize performance. Experiments on COCO and DiffusionDB show that our approach reduces inference time while maintaining visual fidelity, offering a more efficient alternative for text-to-image diffusion models.
