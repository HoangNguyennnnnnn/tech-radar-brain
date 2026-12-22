---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31577
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Scaling Embodiments for Robot Manipulation

> Nguồn: https://arxiv.org/abs/2612.31577 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31577v1 Announce Type: new 
Abstract: Robot foundation models underpin the vision of controlling any robot to perform any task, but existing robot datasets cover only a sparse set of embodiments, fundamentally limiting the breadth of cross-embodiment transfer. We introduce a training recipe that enables a single policy to control robots that differ in sensing, kinematics, dynamics, actuation, and control interfaces, seen or unseen during training. The core idea is to leverage simulation to generate demonstrations from many embodiment variations at scale, and to encode each embodiment as a token that conditions the policy, so that it learns control signals as an explicit function of the embodiment. Trained on public robot datasets and 1.4 million demonstrations across 86,000 generated embodiments from simulation, our policy, CORES, transfers zero-shot to embodiments absent from its training data, including two TidyBots with xArm and Kinova arms, respectively, and a static YAM. These results establish large-scale embodiment variation and explicit embodiment conditioning as a feasible route to generalist policies that broadly transfer across robot embodiments.
