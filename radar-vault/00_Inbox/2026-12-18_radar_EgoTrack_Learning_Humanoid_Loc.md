---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.25410
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# EgoTrack: Learning Humanoid Loco-Manipulation from Human Egocentric Demonstrations

> Nguồn: https://arxiv.org/abs/2612.25410 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.25410v1 Announce Type: new 
Abstract: We present EgoTrack, a two-stage framework for learning humanoid loco-manipulation from egocentric human demonstrations with limited teleoperation. A shared whole-body action space connects public videos, task demonstrations recorded without a robot, and teleoperated episodes. In public videos, we preserve the recorded viewpoint and replace the demonstrator's arms with robot arms that follow the retargeted motion. We use the resulting 308K rendered episodes to pretrain a 6B-parameter world action model that jointly predicts future video and motion. When a humanoid follows a demonstration, tracking errors can shift both its hands and its viewpoint. For task adaptation, we replay the retargeted motion through the deployment controller in simulation and correct wrist and pelvis commands with iterative learning control. We pair the corrected commands with simulated body states and images reconstructed from the head-camera poses of the same rollout. We adapt the model on these examples and a few teleoperated demonstrations. EgoInfra connects capture, alignment, training, and closed-loop deployment through a common episode format. We evaluate a Unitree G1 on three real-world tasks, giving partial credit for completing intermediate stages. With the same teleoperation budget, EgoTrack achieves a mean process success rate of 63.2%, compared with 32.9% for teleoperation alone. Our code and demo are coming soon.
