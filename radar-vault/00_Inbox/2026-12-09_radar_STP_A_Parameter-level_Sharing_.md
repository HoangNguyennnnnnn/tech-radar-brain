---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.11738
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# STP: A Parameter-level Sharing CFD Surrogate Model for Steady and Transient Tasks

> Nguồn: https://arxiv.org/abs/2612.11738 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.11738v1 Announce Type: cross 
Abstract: Fluid dynamics surrogate models based on deep learning have developed rapidly, but current works focus solely on single task, either predicting steady convergent flow fields or inferring unsteady time sequences. In this paper, we propose the Steady-Transient Predictor (STP), a parameter-level sharing multi-task computational fluid dynamics (CFD) surrogate model for both steady and unsteady tasks. The STP has an architecture of two branched encoders, one shared processor, and two branched decoders. Its processor consists of multiple Transolver modules connected in series, which learn the spatial operators of the two-dimensional incompressible Navier-Stokes equations. Its decoder on the transient branch consists of multiple MeshGraphNet (MGN) modules connected in series, which learn the time-discrete integration operator. We employ a batch-level alternating training strategy, enabling it to balance performance across both tasks while avoiding catastrophic forgetting. STP uses one set of trainable parameters to simultaneously solve both steady and transient tasks. The results show that STP successfully captured flow patterns in both tasks sharing one checkpoint, but few bad cases exist. We also trained the STP on two independent processors as an ablation experiment. The results showed that the shared architecture reduced the number of parameters by 24.05%, while improving accuracy by 7.87% for steady tasks. However, in transient tasks, accuracy for single-step predictions decreased by 11.91%, and the long-term extrapolation divergence rate increased by 33.91%. The model capability of STP, including the precision of physical field prediction and the ability to resist error accumulation and pattern collapse during autoregressive rollout, requires further research and optimization.
