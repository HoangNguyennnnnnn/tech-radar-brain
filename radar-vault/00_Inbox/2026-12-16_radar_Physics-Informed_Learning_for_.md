---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19549
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Physics-Informed Learning for Quadrotor Dynamics

> Nguồn: https://arxiv.org/abs/2612.19549 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19549v1 Announce Type: new 
Abstract: A data-driven learned quadrotor dynamic model can predict force and torque based on features such as motor speeds and velocity, but the error in the prediction may accumulate over a long trajectory. We examine several physical constraints to see if they can reduce the error which is accumulated under long trajectories on the NeuroBEM flight dataset. Two models with comparable numbers of parameters, a temporal Kolmogorov--Arnold network (HybridKAN) and a multilayer perceptron (MLP), are used to predict the body-frame force and torque from recent motion and motor speeds. We use three one-frame constraints and two forms of long-trajectory supervision to improve the model. The force and torque constraints improved the local physical responses they targeted, with mixed effects on endpoint position error. Across 13 held-out flights, adding both the terminal-state loss and the velocity checkpoint loss to the model with all three local constraints reduced mean 1-s endpoint position error by 35.9% for HybridKAN and 30.9% for the MLP.
