---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.11791
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# RoT-WAM: Refinement of Transitions for World-Action Models

> Nguồn: https://arxiv.org/abs/2612.11791 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.11791v1 Announce Type: new 
Abstract: World-action models (WAMs) train a robot policy jointly with a prediction of how the scene will change. In Mixture-of-Transformers (MoT) WAMs such as FastWAM, this prediction is detached from the policy: a visual expert predicts future frames without reading the actions and this prediction is discarded at test time, so the action expert attends to cached observation features by appearance alone. We propose Refinement of Transitions (RoT), which couples the prediction with the policy's attention. RoT keeps a transition state with one token per observation patch inside the action expert. Layer by layer within each forward pass, the action tokens write into this state through their action-to-patch attention and read it back both as a bias on that attention and as a pooled residual. In place of video generation, a linear head on the final state regresses the per-patch latent change of the backbone's frozen VAE, supervising the state with scene change rather than appearance. Without robot-policy pretraining, RoT-WAM outperforms a matched MoT-WAM by 5.0 points with LingBot-Video-1.3B and 5.4 points with Wan2.2-TI2V-5B on LIBERO-Plus, and by 4.3 points on bimanual RoboTwin 2.0, while achieving comparable performance on LIBERO. Ablation studies show that leaving the state unread, removing the bias, writing it without the action tokens, breaking its patch alignment, or supervising appearance instead of change each forfeits most of the gain. The state forms at the first denoising step from the task context and current views, while the chunk being denoised adds its motion direction; a single RoT-WAM step outperforms MoT-WAM at every tested step count on LIBERO-Plus. Code and checkpoints will be released.
