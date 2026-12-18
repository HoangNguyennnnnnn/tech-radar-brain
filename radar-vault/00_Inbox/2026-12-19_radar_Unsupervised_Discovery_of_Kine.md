---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28315
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Unsupervised Discovery of Kinematics-Regularized Action Abstractions for Robotic Manipulation

> Nguồn: https://arxiv.org/abs/2612.28315 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28315v1 Announce Type: new 
Abstract: Robots can perform increasingly diverse manipulation tasks, yet bridging short action chunks and whole processes for long-horizon execution remains challenging. In this work, we propose a variational framework for the unsupervised discovery of action abstractions from unsegmented demonstrations. Our central insight is that an effective action abstraction should capture a manipulation segment that is both learnable by the action policy and consistent in its local kinematic process. To realize this, we jointly infer variable-length skill segments and assignments by coupling action reconstruction with shared motion templates. These discovered abstractions in turn supervise specialized action experts and a causal router, enabling adaptive, coherent skill execution across long horizons. On RoboTwin, our method discovers four reusable skills, each parameterized by a 65M-parameter MLP expert, achieving a 90.7% average success rate. Real-robot evaluations across four tasks further yield a 79.5% mean success rate, outperforming $\pi_{0.5}$ by 14.5 percentage points while enabling multi-stage towel manipulation and few-shot cross-task adaptation.
