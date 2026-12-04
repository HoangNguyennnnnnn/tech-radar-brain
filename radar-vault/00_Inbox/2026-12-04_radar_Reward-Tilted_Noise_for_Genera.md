---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03730
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Reward-Tilted Noise for Generative Robot Policies

> Nguồn: https://arxiv.org/abs/2612.03730 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03730v1 Announce Type: new 
Abstract: A pretrained robot policy may produce successful behaviors yet sample them too rarely. We introduce Reward-Tilted Noise (RTN), which learns an observation-conditioned distribution over a frozen policy's input noise. An action-space critic learns from logged or newly collected transitions without requiring the noise inputs that generated them. Critic values define a noise target that induces a reward-tilted action distribution. We approximate this target with a Gaussian noise actor, trained using score-function updates and KL regularization toward the prior. Training requires no differentiation through the generator or critic, and deployment uses one actor pass and one generator call without critic evaluation or candidate selection. Task-specific RTN actors improve the frozen $\pi_{0.5}$ policy's average success across MetaWorld's 50 tasks from 55.3% to 67.6%, compared with 65.7% for DSRL-SAC. On LIBERO-10, a shared RTN noise actor achieves 46.8% success, compared with 45.2% for DSRL-SAC and 42.6% for $\pi_{0.5}$.
