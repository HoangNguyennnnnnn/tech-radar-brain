---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23736
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# R2DL: Feedforward Motion Compensation for Tendon-Driven Continuum Manipulators under Load Using RL-Guided Calibration

> Nguồn: https://arxiv.org/abs/2612.23736 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23736v1 Announce Type: new 
Abstract: Accurate motion control of tendon-driven continuum manipulators is challenging under load due to deformation, friction, and hysteresis. Calibration using nominal tendon commands may leave desired configurations underrepresented, limiting feedforward accuracy. Feedback control can correct errors but requires configuration sensing, which can be difficult in surgery. We propose R2DL, a framework that uses reinforcement learning (RL) to calibrate feedforward motion compensation. A deep Q-network (DQN) iteratively adjusts tendon commands with backbone-marker feedback. The DQN policy is trained once at 50 g and deployed at 0, 50, and 100 g to collect configuration-command pairs. Temporal convolutional networks (TCNs) learn inverse mappings and generate commands from desired-angle histories without runtime pose or tension feedback. Separate TCNs on a planar 1-DOF manipulator yield mean in-plane tip errors of 1.93, 1.67, and 1.62 mm at 0, 50, and 100 g. At 100 g, error is 60% lower than with the same TCN architecture trained on nominal-command data. A separate model conditioned on the known payload achieves mean errors of 1.28-2.79 mm at unseen static payloads of 20, 70, and 120 g.
