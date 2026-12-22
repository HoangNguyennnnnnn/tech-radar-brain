---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29886
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# GeoFirst: Learning World-Consistent Geometry for Robust Robot Manipulation

> Nguồn: https://arxiv.org/abs/2612.29886 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29886v1 Announce Type: new 
Abstract: World-action models (WAMs) have shown promise for embodied intelligence, but their core value lies in the latent representations learned through prediction rather than explicit future imagination. Existing WAMs rely on RGB video prediction, which lacks 3D geometric structure, while depth-based approaches treat depth as an auxiliary task from limited viewpoints---yielding representations that lack cross-view consistency and degrade under observation perturbations. We present \textbf{GC-WAM} (Geometry Consistent World-Action Model), which replaces RGB video prediction with metric depth prediction as the primary future-state supervision signal, encouraging the video foundation model to learn geometry-grounded latent representations rather than appearance-centric ones. GC-WAM introduces per-view depth normalization to preserve geometric detail across camera views, cross-view world consistency via an InfoNCE-based loss for viewpoint-invariant representations, and a geometry-first curriculum that first learns geometry then jointly learns geometry and action. Experiments on LIBERO Plus show that GC-WAM achieves \textbf{79.7\%} average success rate (\textbf{+29.8 pp} over the RGB baseline) and \textbf{82.3\%} with embodied pre-training, and reaches \textbf{85.4\%} Clean2Clean on RobotTwin; controlled analyses show that frozen-feature geometry readouts track policy success and that the gains stem primarily from our objective design rather than pretraining initialization. \textbf{Different Views, Same World.
