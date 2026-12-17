---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23178
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Numbers Matter: Rethinking Numerical Reasoning for CAD Generation

> Nguồn: https://arxiv.org/abs/2612.23178 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23178v1 Announce Type: new 
Abstract: Recent advances in multimodal large language models have enabled the generation of executable parametric CAD programs from images, combining modeling operations with numerical parameters. Yet, knowing which operations to perform is not enough to reconstruct the correct geometry; the numerical parameters determine what these operations actually construct. Unlike ordinary text, CAD numbers are continuous and spatially interdependent, jointly defining the final 3D shape. While existing methods largely focus on planning modeling operations, numerical parameters are still commonly predicted as text tokens, without fully capturing their underlying structure. To address this, we propose NumCAD, which models numerical structure both across parameters and within individual values. First, we propose a Numeric Structure-Aware Loss that incorporates numerical proximity and place-value information into token-level supervision through digit-wise interval distances. Second, we introduce a Numeric Blueprint that establishes the coarse spatial layout of each construction step in a canonical coordinate system, guiding precise parameter generation. Furthermore, we leverage the executability of CAD programs to develop geometry-feedback-guided self-distillation, which selects high-quality construction trajectories through geometric verification and distills them back into the model. Experimental results show that our method outperforms existing approaches conditioned on both multi-view images and point clouds, despite using only a single image as input. Project link: https://tanxserious.github.io/NumCAD/.
