---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.25700
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# World-Model-Based System Identification and Adaptive Humanoid Control

> Nguồn: https://arxiv.org/abs/2612.25700 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.25700v1 Announce Type: new 
Abstract: Efficient and reliable system identification is essential for bridging the sim-to-real gap and adapting robot policies to changing physical conditions. We present WMsysID, which leverages differentiable world models for system identification in both model-based and model-free reinforcement learning. By optimizing dynamics parameter inputs to minimize multi-step prediction errors on hardware rollouts, WMsysID enables gradient-based identification without requiring simulator evaluations. WMsysID generalizes across diverse robot morphologies, including humanoids, quadrupeds, and robotic manipulators, achieving accurate identification within seconds in simulation. WMsysID scales from 5 to 94 domain randomization (DR) parameters with only a modest increase in computation time, achieving a normalized identification error of 0.073 when jointly estimating 65 humanoid dynamics parameters. Through an extensive identifiability analysis, we demonstrate that calibrated loss curvature provides a meaningful measure of identification uncertainty and enables the detection of unreliable parameter estimates. On humanoid hardware, uncertainty-aware DR refinement facilitates real-to-sim iteration, reducing unwanted stepping from 24.9\% to 5.9\%. The computational efficiency of WMsysID further enables online payload identification and provides updated dynamics parameter estimates as privileged observations to a dynamics-conditioned policy, reducing post-stop stepping from 32.2\% to 19.0\% when carrying a payload.
