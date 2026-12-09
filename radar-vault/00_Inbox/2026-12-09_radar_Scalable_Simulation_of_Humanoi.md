---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12146
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Scalable Simulation of Humanoid Walking on Sand with Learned Contact

> Nguồn: https://arxiv.org/abs/2612.12146 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12146v1 Announce Type: new 
Abstract: Training humanoid walking policies on sand requires predicting how yielding terrain changes foot contact forces. The material point method (MPM) resolves this interaction accurately, but simulating particles makes policy training expensive. We test whether explicit particles can be replaced during training by the deforming local sand surface, the geometry of the intruding body, and its recent motion. We introduce Neural Sand Contact (NeSC), a learned contact surrogate coupled to a rigid-body simulator. Trained only on scripted MPM contacts, NeSC updates a terrain elevation map, predicts for each surface element of the foot the maximum force the sand can resist in a given direction of motion, and applies the contact force and torque within these limits that most reduce the foot's kinetic energy (maximum dissipation). On held-out MPM contacts with prescribed body motions, NeSC nearly halves force prediction error relative to resistive force theory (RFT), a widely used reduced-order model of granular resistive forces, fitted to MPM contacts (32.1 % versus 60.7 % normalized RMSE). Humanoid policies trained with NeSC on planar sand transfer zero-shot to a full MPM sand bed across flat, sloped, and unseen uneven terrains without falling, matching policies trained in local moving-patch MPM in speed tracking (89-96 % versus 85-90 % of commanded speed). In three hardware trials, a NeSC-trained policy walks on real sand tilted up to 20 degrees. These results suggest that a learned contact model can replace particle simulation for humanoid walking on sand, and its higher throughput accelerates policy training 60-fold (120 to 2 GPU-hours).
