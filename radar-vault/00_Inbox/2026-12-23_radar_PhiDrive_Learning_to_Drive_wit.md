---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32028
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# PhiDrive: Learning to Drive with Physics-Inspired Risk Potentials

> Nguồn: https://arxiv.org/abs/2612.32028 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32028v1 Announce Type: new 
Abstract: End-to-end autonomous driving has made substantial progress in routine scenarios, yet reliable decision-making in challenging long-tail scenarios remains difficult. Addressing this challenge requires policies to understand how surrounding traffic participants constrain ego motion across space and time. Inspired by the relationships among sources, potentials, and gradients in physical fields, we propose PhiDrive, a vision-language-action framework that learns traffic risk potentials before learning driving actions. Each traffic participant is modeled as a moving source of an anisotropic scalar potential, whose orientation, spatial extent, and strength are determined by its state and geometry. Temporal propagation and multi-source superposition combine these local contributions into a shared risk potential landscape. Potential values describe the spatial distribution of traffic influence, while negative gradients indicate directions of local potential decrease. To incorporate this structure into driving representations, we jointly supervise the adaptation of pretrained visual memory using potential values, spatial derivatives, and source attributes before trajectory learning. A conditional flow expert then integrates the adapted visual memory with explicit field memory to learn driving from expert trajectories, followed by Risk-GRPO policy refinement using driving rewards. PhiDrive achieves 92.84 PDMS with NAVSIM v1 evaluation and 86.29 EPDMS using v2 metrics. Stratified analysis further shows pronounced gains on difficult scenes: on 1,298 baseline-defined difficult scenes, mean PDMS improves by 86.2% before reward refinement. Risk potentials thus provide a unified, physics-inspired representation connecting traffic geometry, visual representation learning, and driving behavior.
