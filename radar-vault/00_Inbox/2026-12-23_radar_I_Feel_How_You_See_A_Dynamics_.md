---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31969
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# I Feel How You See: A Dynamics Model for Predicting Forces and Kinematics for High-Touch Robotic Manipulation

> Nguồn: https://arxiv.org/abs/2612.31969 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31969v1 Announce Type: new 
Abstract: In contact-rich manipulation, forces and torques are the fundamental drivers of contact dynamics, dictating how objects move and react to manipulation. Yet most world models today forgo the grounding that comes from predicting plausible force/torque (F/T) traces alongside their predicted robot trajectories. Addressing this gap, we present a Bin Dynamics Model, BDM, for robotic bin stowing via different space-creating sweep motions. Conditioned solely on pre-contact information (an RGB-D image, item segmentation, and the planned blade sweep), a single flow-matching velocity field jointly generates two latent streams: a physics latent that decodes to the full F/T trace and end-effector trajectory, and a vision latent that predicts the DINO embeddings of the post-contact scene. Evaluated on real-robot cycles, BDM reduces trajectory CRPS by ~75% (0.009 vs. 0.036) over the strongest generative action-model baseline and trajectory RMSE by ~26% (0.025 vs. 0.034 m) over the strongest baseline overall. Lightweight heads on the predicted latents further drive downstream tasks such as predicting the space created after a sweep, reaching sub-centimeter accuracy compared to a task-specific regression baseline.
