---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19323
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Action-Free Spatial Supervision Boosts Hand-Eye Generalization

> Nguồn: https://arxiv.org/abs/2612.19323 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19323v1 Announce Type: new 
Abstract: Visuomotor policies learn to predict robot actions from visual observations, but the spatial correspondence between the observed scene and end-effector actions is often left implicit by behavior cloning. We present Spatially Aligned Policy (SAP), which explicitly grounds visual representations in the robot's spatial configuration through action-free camera-frame end-effector (camera EEF) pose supervision. SAP uses a shared visual representation to predict the camera EEF pose and condition an action expert that predicts action chunks from visual features and proprioception. Crucially, camera EEF labels can be obtained independently of robot action demonstrations: robot kinematics and camera geometry in high-fidelity simulation provide spatial supervision for rendered images from additional viewpoints and target embodiments. This allows SAP to learn spatially grounded representations beyond the views and embodiments covered by action demonstrations, while requiring only RGB images and proprioception at deployment, without depth perception or camera calibration. Across four RoboSuite tasks, SAP improves held-out-view success by 31\% and target-embodiment success by 15\% compared with visuomotor baselines; on two RoboTwin tasks spanning five embodiments, SAP raises mean novel-embodiment success from 47.3\% to 64.6\% with action demonstrations from Aloha alone. Experiments on three bimanual tasks further demonstrate consistent improvements under viewpoint shifts in simulation and on real robots. SAP also enables transfer from YAM to Flexiv using target-embodiment camera EEF supervision without target-robot action demonstrations, improving 11\% mean task progress compared with the behavior cloning baseline.
