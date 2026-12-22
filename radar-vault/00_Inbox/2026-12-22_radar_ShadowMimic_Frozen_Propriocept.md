---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29589
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# ShadowMimic: Frozen Proprioceptive Dynamics for Humanoid Motion Tracking and Structured Hardware Adaptation

> Nguồn: https://arxiv.org/abs/2612.29589 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29589v1 Announce Type: new 
Abstract: World-model humanoid trackers can now train on a single GPU, yet their dynamics models rely on privileged simulator states and cannot be used onboard to diagnose latency, hardware wear, or unmodeled payloads. We present ShadowMimic, which pairs a proprioceptive whole-body motion tracker with a single frozen proprioceptive dynamics predictor reused across two timescales: online delay compensation and blind actuator identification from short onboard logs without motion capture, torque sensors, or simulator rollouts. Using the identified actuator profile for offline policy adaptation, we study which dynamics errors matter for closed-loop control. On two contrasting simulated plants, structured physical surrogates yield higher closed-loop completion than learned residual MLPs despite higher one-step prediction error. Across six out-of-family plants, adaptation recovers most of the oracle completion gap under actuator and inertial mismatch (with limited stance-slip recovery), but shows no detectable recovery under low ground friction. Conditioning the training-time world model alone on one cohort bit recovers most of the benefit of joint world-model and critic conditioning without adding actor inputs. On a physical Unitree G1 carrying an unmodeled chest payload, blind identification from unrelated dance logs enables one adapted policy to complete loaded kicks without safety stops while retaining unloaded execution, and lowers joint tracking error across alternating paired trials under severe leg-gain degradation.
