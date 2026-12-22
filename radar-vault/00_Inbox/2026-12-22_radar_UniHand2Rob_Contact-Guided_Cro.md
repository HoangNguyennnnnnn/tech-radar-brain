---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30212
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# UniHand2Rob: Contact-Guided Cross-Morphology Latent Space for Unified Hand-to-Robot Dexterous Manipulation

> Nguồn: https://arxiv.org/abs/2612.30212 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30212v1 Announce Type: new 
Abstract: Transferring human dexterous manipulation to diverse robot hands is challenging because each morphology needs distinct joint trajectories for the same interaction. Departing from pose-centric transfer, we observe that object motion and temporal contact evolution are more consistent across morphologies than joint trajectories. We propose UniHand2Rob, which factorizes manipulation into a shared object-centric interaction representation and morphology-specific motion realization. The shared representation is a latent space anchored by object motion and contact evolution. HandVAE establishes a reference by projecting human hand parameters, object trajectories, and geometry-derived contact sequences into this space. Morphology-specific RobotVAEs map paired qpos trajectories into the same space and align them with the reference, associating distinct joint motions with a common interaction structure. Within this shared space, CP-Flow generates complete object-centric latent trajectories conditioned on task text, object geometry, prescribed object motion, and contact proposals. RobotVAE decoders then realize them as morphology-specific qpos trajectories. Experiments on three HOI datasets with six trained hand morphologies, seventh-hand adaptation, and execution in simulation and on a real robot validate this factorization through improved motion fidelity and contact preservation.
