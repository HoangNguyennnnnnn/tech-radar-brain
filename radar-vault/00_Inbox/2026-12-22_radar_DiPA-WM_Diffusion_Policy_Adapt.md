---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29789
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# DiPA-WM: Diffusion Policy Adaptation with Continual World Modeling

> Nguồn: https://arxiv.org/abs/2612.29789 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29789v1 Announce Type: new 
Abstract: World models enable sample-efficient policy learning by allowing agents to optimize action decisions through rollouts based on physical environment representation. In the offline-to-online reinforcement learning setting, the data distribution often shifts as the policy improves, requiring the world model to continuously adapt to on-policy data. In this work, we propose DiPA-WM (Diffusion Policy Adaptation with Continual World Modeling), which addresses this tension through a factorized two-stage design, outlined as follows. In Stage 1, the world model is pretrained on offline data and a 1-step Gaussian policy is learned over imagination; and the context encoder is frozen after Stage 1 training. In Stage 2, a diffusion policy is initialized via behavior cloning and then trained further over imagination while the adapter is updated on freshly collected on-policy data. The frozen context encoder provides stationary conditioning features, mitigating representation drift; the world model adapter enables continual adaptation of the world model dynamics to the evolving policy distribution. To address possible non-stationarity, we further develop a nested two-loop adaptation for the world model and diffusion policy, facilitated by periodic updates of context encoder on a larger timescale. DiPA-WM is modular and general: it consistently improves multiple diffusion policy optimization methods across continuous locomotion, robotic manipulation, and autonomous driving benchmarks, outperforming frozen-world-model and model-free baselines without modifying any core training objectives.
