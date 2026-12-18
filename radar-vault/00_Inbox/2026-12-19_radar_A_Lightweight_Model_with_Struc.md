---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27980
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# A Lightweight Model with Structured Actuation Memory for Full-Centerline Prediction of a Tendon-Driven Continuum Robot

> Nguồn: https://arxiv.org/abs/2612.27980 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27980v1 Announce Type: new 
Abstract: Reliable whole-body models are needed for collision-aware planning and shape-aware control of continuum robots. In tendon-driven systems, however, friction, slack, and transmission hysteresis cause the same tendon command to produce different shapes depending on the preceding loading path. This paper presents a compact, command-only model for history-dependent full-centerline prediction. The model factorizes temporal and spatial structure. A ten-dimensional causal state combines current actuation, filtered rate, and multiscale vector-stop memory, while eight learned bend modes and fixed-length kinematics represent the robot centerline. A linear readout augmented with Gaussian radial-basis features maps the history state to the bend-mode amplitudes, yielding a finite-dimensional and analytically differentiable state-space model. We evaluate the method on 14 held-out physical trajectories of a tendon-driven continuum robot. The model achieves a mean pointwise centerline error of $16.05\pm0.26$ mm, or $3.62\pm0.06$% of backbone length. In 195 pairs of states reached at nearly identical commands after different loading paths, structured history reduces prediction error by 29.2% relative to a current-command model. The proposed model also outperforms the evaluated GRU, LSTM, and causal-TCN baselines. Compared with the closest baseline, a 69,591-parameter GRU, it reduces error by 9.1% using a 216-coefficient readout and 608 stored values in total. Sequential prediction with an analytic Cartesian Jacobian requires $50.43$ $\mu$s median computation time. These results show that structured actuation memory can resolve substantial command-to-shape ambiguity while providing an efficient full-backbone model suitable for future optimization-based planning and control.
