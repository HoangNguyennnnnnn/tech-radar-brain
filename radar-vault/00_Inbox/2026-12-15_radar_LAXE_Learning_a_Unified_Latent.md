---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17745
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# LAXE: Learning a Unified Latent Action Space across Embodiments

> Nguồn: https://arxiv.org/abs/2612.17745 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17745v1 Announce Type: new 
Abstract: Training one robot policy on data from robots with different action spaces and human videos without actions at all is difficult. Prior work keeps a separate action head for each robot, or learns latent actions from video that still need a decoder trained for each robot. We instead learn a cross-embodiment latent action space for all of them by training a latent action encoder and adapting a world action model (WAM) as its decoder. The encoder compresses video frames of any embodiment into latents, and the WAM decodes the latents into videos and embodiment-specific actions. The learned latents represent actions better than those of previous latent action models, and they transfer across camera viewpoints and embodiments, from one robot to another and even from hand videos we recorded at home to robots. A latent policy that only predicts these latents outperforms the open-source state of the art on RoboLab-120. We also demonstrate that one shared latent head scales up to multi-embodiment pretraining and performs better than per-embodiment action heads. Together, these results point to a simple recipe for robot learning: learn the latent action space first, train latent policies in it on data from any robot or human, and let the general decoder turn latents into any robot's actions.
