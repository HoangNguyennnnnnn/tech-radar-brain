---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32465
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Fast Online Learning for Magnetic Control

> Nguồn: https://arxiv.org/abs/2612.32465 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32465v1 Announce Type: new 
Abstract: Electromagnetic navigation systems provide the actuation bandwidth needed for fast motion, but effects that are difficult to model, such as the elastic coupling of a continuum robot or nonlinearities of the magnetic field, limit tracking accuracy. We learn a feedforward wrench that compensates for these effects from scratch on the real-world system within minutes. A network predicts the wrench from a window of the reference trajectory and augments a pre-designed feedback controller. After each iteration, a quasi-Newton update uses the measured tracking error and a linear model to estimate the gradient and curvature of the tracking loss. We either derive this model analytically or identify it in the frequency domain. Compared with feedback control alone on unseen trajectories, the learned wrench enables simultaneous tip position and orientation tracking on a magnetic continuum robot and reduces the RMS tip position error from 4.5 to 1.2 mm at a peak tip speed of about 8 cm/s. On a magnetic levitator, it reduces RMS position error from 20.7 to 1.7 mm at peak speeds above 35 cm/s. With the approximate gradient, learning converges within 20 minutes on the continuum robot and 15 minutes on the levitator. Increasing the training speeds in stages allows the levitator to reach 50 cm/s, where feedback control alone fails. Combined with a higher-level controller, the learned wrench also enables the continuum robot to balance a ball on its tip.
