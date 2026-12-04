---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.05279
published: "Fri, 04 Dec 2026 00:00:00 -0500"
---

# FlowForce: Hand Contact Force Estimation from Surface Electromyography via Conditional Flow Matching

> Nguồn: https://arxiv.org/abs/2612.05279 · 📅 Fri, 04 Dec 2026 00:00:00 -0500

arXiv:2612.05279v1 Announce Type: new 
Abstract: Hand contact force is fundamental to grasping and manipulation, and its estimation supports prosthetic control, immersive interaction, and robot learning. Forearm surface electromyography (sEMG) offers a non-invasive alternative to instrumented gloves and force plates. However, surface electrodes record mixed motor-unit activity and only partially observe the physiological state that generates force. Thus, an sEMG observation can be compatible with multiple per-region force outcomes, whereas existing deterministic regressors return only a single estimate. To address this, we present \textbf{FlowForce}, a conditional flow-matching framework that jointly trains an sEMG encoder and a velocity field for stochastic force estimation. A locally consistent mean-velocity head retains stochastic sampling while reducing each prediction to a single forward pass. Across three public benchmarks spanning 8 to 64 sEMG channels, FlowForce outperforms all evaluated sEMG-only baselines in both point accuracy and probabilistic scoring. The improvement extends to cross-subject and cross-task transfer. On the PiMForce benchmark, FlowForce also surpasses the camera-assisted baseline under the standard evaluation protocol. Per-region analysis further shows that gains concentrate at palm regions, where forearm muscle activation is especially spatially mixed in surface recordings. Overall, learning force distributions better accommodates the variability of sEMG-to-force mapping while maintaining point accuracy and inference speed. Code is available at https://github.com/QIFENGA/FlowForce
