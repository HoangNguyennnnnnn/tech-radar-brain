---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19473
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Navigate By Abstraction: Learning Accurate Quadruped Navigation on Rough Terrain

> Nguồn: https://arxiv.org/abs/2612.19473 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19473v1 Announce Type: new 
Abstract: Autonomous quadruped navigation over rough terrain has primarily focused on relatively open spaces, whereas navigation in such terrain within highly constrained environments remains largely unexplored. Existing methods typically assume the robot moves as commanded and approximate its shape with fixed geometric primitives, overlooking terrain-induced motion deviations and leg configurations, which are tolerable in open spaces but risk collisions in tight spaces. To fill this gap, we present Navigate By Abstraction (NBA), the first method for accurate quadruped navigation over rough terrain in highly constrained environments. NBA learns a whole-body abstraction of the robot under a given locomotion policy: a dynamics component predicts the base pose and joint angles with a terrain-conditioned recurrent graph neural network, and a geometric component reconstructs the robot's shape from these predictions and restricts fine collision checks to the highest-risk body parts. Since learned abstractions are often specific to the underlying locomotion policy, a hypernetwork conditioned on a pretrained foundation model generates them for fine-tuned and unseen policies in a few-shot or zero-shot manner. We hypothesize that terrain-conditioned whole-body prediction and selective collision checking enable accurate real-time navigation, and that generated abstractions outperform baselines trained on the target policy's full data. In preliminary simulations, NBA reduces position prediction error by 32% and the collision rate by 55%, and improves the navigation score by 16% over the strongest baseline. Real-world experiments on the Unitree Go2 further show that NBA reduces position prediction error by 21% and achieves better navigation performance.
