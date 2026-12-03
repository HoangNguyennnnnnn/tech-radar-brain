---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02959
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# MCSP: Incorporating multi-view coherence and shape priors in diffusion models for tooth generation

> Nguồn: https://arxiv.org/abs/2612.02959 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02959v1 Announce Type: new 
Abstract: The generation of a missing tooth plays an important role in medical treatment and pattern recognition. However, diffusion models in multiview editing depend on score distillation sampling (SDS) to enforce 3D awareness, which cannot model the joint image distribution of multiple views. In addition, the collision avoidance term in neural radiance field (NeRF) fine-tuning often yields odd results due to the lack of shape prior for human teeth. In this paper, we propose MCSP incorporating Multiview Coherence and Shape Priors, where a multiview score distillation function (MSDS) is formulated during the multiview editing stage by incorporating a compatibility function that encodes inter-view coherence, which is based on image-to-image translation and reconstruction loss. Moreover, the defective tooth is renovated by adding shape priors distilled by a diffusion model and encouraging the consistency between this tooth prior and the generated tooth to avoid collision conflict. The experimental results on two tooth generation datasets indicate that our approach improves the multiview consistency and realism of the generated teeth by a margin compared to the prevailing approaches. Project page: https://songqt3.github.io/CrownDesign/.
