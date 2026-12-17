---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23747
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Fractional Score Probability Flows for L\'{e}vy Bridge Generative Models

> Nguồn: https://arxiv.org/abs/2612.23747 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23747v1 Announce Type: new 
Abstract: Diffusion models and diffusion bridge models utilize Brownian motion as the forward dynamic process, which corresponds to the local score function as the additional drift for inverse sampling. In recent years, the non-Gaussian dynamics have demonstrated improved performance in generation and translation tasks. In this paper, we focus on the bridge model driven by the L\'{e}vy process and develop the corresponding reverse sampler. Specifically, we find that both the conventional score function and fractional score are insufficient to construct the L\'{e}vy bridge models. Instead, we introduce the ordered bridge fractional score. To address the difficulty of reverse jump sampling, we derive a deterministic ordinary differential equation (ODE) with the same time marginals and derive the velocity field that needs to be learned by the neural networks. It is shown that the denoising score matching (DSM) framework is still applicable for L\'{e}vy bridge models. As a complementary analysis, the theoretical behaviors and properties of the L\'{e}vy bridge models and sampling algorithm are analyzed. Experimental validations are conducted on several datasets, e.g., CIFAR-10, CelebA-64 and AFHQ-64. Our approach achieves the best performance on the considered tasks, including image denoising and inpainting, with different metrics.
