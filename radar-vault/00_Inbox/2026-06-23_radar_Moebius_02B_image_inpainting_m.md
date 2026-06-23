---
created: 2026-06-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://hustvl.github.io/Moebius/
published: "Mon, 22 Jun 2026 13:53:02 +0000"
---

# Moebius: 0.2B image inpainting model with 10B-level performance

> Nguồn: https://hustvl.github.io/Moebius/ · 📅 Mon, 22 Jun 2026 13:53:02 +0000

Moebius: 0.2B Lightweight Image Inpainting Framework with 10B-Level Performance 
 Kangsheng Duan 1, * Ziyang Xu 1, * ,† Wenyu Liu 1 Xiaohu Ruan 2 Xiaoxin Chen 2 Xinggang Wang 1,📧 
 (*) Equal Contribution, ( † ) Project Leader, ( 📧 ) Corresponding Author. 
 1 Huazhong University of Science and Technology 2 VIVO AI Lab 
 Paper Code BibTex 
 
 
 
 
 
 Abstract 
 While 10B-level industrial foundation models have pushed the boundaries of image inpainting, their prohibitive computational costs severely hinder practical deployment. Constructing a highly optimized task-specific specialist offers a promising solution; however, extreme structural compression inevitably triggers a severe representation bottleneck. To conquer this, we propose Moebius, a highly efficient lightweight inpainting framework. We systematically reconstruct the diffusion backbone by introducing the Local-λ Mix Interaction (LλMI) block. Comprising Local-λ and Interactive-λ modules, it elegantly summarizes spatial contexts and global semantic priors into fixed-size linear matrices, preserving complex latent interactions while drastically shedding parameters. Furthermore, to unlock the full representational capacity of this highly compact architecture, we synergistically pair it with an adaptive multi-granularity distillation strategy. Operating strictly within the latent space to avoid expensive pixel-space decoding, this strategy dynamically balances multiple gradient-based losses to achieve high-fidelity alignment. Extensive experiments across natural and portrait benchmarks demonstrate that this optimal synergy enables Moebius to rival or even surpass the generation quality of the 10B-level industrial generalist FLUX.1-Fill-Dev. Remarkably, Moebius achieves this using less than 2\% of the parameters (0.22B vs. 11.9B) while delivering a >15× acceleration in total inference time, setting a new efficiency standard for high-fidelity inpainting. 
 
 
 
 
 Method 
 Overall pipeline of Moebius. We adopt the 
