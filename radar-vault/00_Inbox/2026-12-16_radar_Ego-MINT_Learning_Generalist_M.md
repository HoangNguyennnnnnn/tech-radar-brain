---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19892
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Ego-MINT: Learning Generalist Manipulation Policies from Ego-Centric Human and Robot Data

> Nguồn: https://arxiv.org/abs/2612.19892 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19892v1 Announce Type: new 
Abstract: Training a foundational vision-language-action (VLA) policy across robot demonstrations, human demonstrations, and unlabeled egocentric videos faces embodiment mismatch and asymmetric supervision. Under this heterogeneity, exact trajectories rarely transfer, whereas abstract behaviors do. To this end, we introduce Ego-MINT, trained on 11,128 h of heterogeneous robot and human data. Ego-MINT maps human hands to virtual parallel-jaw grippers, anchors actions in the initial head-camera frame, and encodes videos and actions into a shared coarse-to-fine behavior vocabulary via latent alignment and cross-modal reconstruction. The policy performs next-scale autoregressive behavior-token prediction, trained with adaptive prefixes for videos and full sequences for actions, and uses a flow-matching expert to ground the behavior tokens in continuous actions. Experiments show that Ego-MINT outperforms representative foundation policies such as $\pi_{0.5}$ and GR00T in multi-task learning across LIBERO, RoboTwin, and RoboCasa365 and achieves significantly stronger out-of-distribution performance. Real-robot experiments show that Ego-MINT learns effectively from new human-robot data mixture.
