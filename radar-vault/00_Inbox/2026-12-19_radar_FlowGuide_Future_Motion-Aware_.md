---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27577
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# FlowGuide: Future Motion-Aware Attention with Hazard Anticipation for Monocular End-to-End Driving

> Nguồn: https://arxiv.org/abs/2612.27577 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27577v1 Announce Type: new 
Abstract: Despite rapid progress in end-to-end autonomous driving, two questions often remain open for learned driving policies that map camera images directly to actions: what they attend to, and whether they anticipate the motion of other road users. We present FlowGuide, to the best of our knowledge the first monocular end-to-end driving model to guide attention and anticipate hazards with predicted future optical flow, without LiDAR, multi-camera setups or language models. Unlike prior methods that consume observed flow as an input or auxiliary task, FlowGuide forecasts multi-scale future flow and trains its spatial attention towards where motion is about to change. From the same flow prediction it derives a hazard signal, which an inference-time arbitration mechanism uses to trigger early braking. In closed-loop CARLA evaluation on the LAV routes, FlowGuide raises the driving score of its backbone by 28% and the infraction score by 24%, with 57% fewer collisions with moving actors and 63% fewer with cyclists. It shows the smallest deviation from its expert's driving performance among the compared imitation agents. With the same settings, it also outperforms the baseline on Longest6 by 24% in driving score. Ablations attribute the gain to anticipation rather than to the flow as an extra signal. Feeding the observed flows to the backbone as input degrades driving, and supervising the flow head on observed instead of future frames removes the gain. Attention guided by the predicted future flow is grounded, covering 4x more of the traffic actors than the baseline's attention and attending, 2 s in advance, to the actor that triggers the expert's braking. Code will be made publicly available.
