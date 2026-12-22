---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31971
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Does Reasoning Autonomously Drive? Enforcing Reasoning In VLAs with REnF

> Nguồn: https://arxiv.org/abs/2612.31971 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31971v1 Announce Type: new 
Abstract: Reasoning is expected to help vision-language-action (VLA) models drive in out-of-distribution (OOD) situations. However, recent works challenge this expectation, showing that reasoning tokens bear little causal relationship to the predicted actions. This raises the question of how reasoning VLAs act in extreme driving cases and OOD situations. This work provides a systematic view of the problem. Our analysis shows that reasoning carries real information, but it is systematically \emph{ignored} during trajectory production in normal driving. In most driving scenes the vehicle only needs to go straight ahead, so the models learn to produce their final straight driving action without the need of reading the reasoning tokens. In OOD and extreme driving situations, the reasoning tokens become significantly more relevant to the trajectory, yet they continue to be ignored. This combination is the root cause of the weak causal relationship between reasoning and action. We propose a method, named Reasoning Enforcement (REnF), that strengthens the influence of the reasoning tokens during trajectory sampling. One important observation is that in extreme driving and OOD situations, the reasoning model is also more likely to hallucinate. To limit the consequences of hallucinated reasoning in these cases, we propose the VLA Trajectory Scorer (VLATS), a scorer trained on NavSIM with trajectories from the VLAs and from REnF. It detects the trajectories, obtained through reasoning, that would cause accidents with other objects or leave the map. Together, REnF and VLATS achieve 15\% to 35\% improvement on OOD settings and hard driving cases.
