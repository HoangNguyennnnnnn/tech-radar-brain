---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19520
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# ChassisHarness: Physics-Aware Safe Coordination of Autonomous Driving and Intelligent Chassis

> Nguồn: https://arxiv.org/abs/2612.19520 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19520v1 Announce Type: new 
Abstract: Autonomous driving (AD) stacks and over-actuated intelligent chassis systems remain structurally decoupled: upstream planners typically generate kinematic paths under nominal road-adhesion assumptions, whereas downstream chassis actuators (active front steering (AFS), direct yaw-moment control (DYC), anti-lock braking systems (ABS), and active suspension) must jointly contend for a coupled tire friction circle. Although foundation-model driving agents promise predictive semantic reasoning, generic software harnesses based on schema checks and fixed timeouts cannot bound nonlinear tire dynamics under visual hallucinations or heavy-tailed inference delays. To bridge this gap, this paper proposes ChassisHarness, a physics-aware control-theoretic harness framework instantiating Agent = Model + Harness + Skills across decoupled timescales for AD-chassis coordination. Its deterministic safety kernel unifies four orthogonal pillars---capability estimation, control barrier filtering, dwell-time switching stability, and latency-aware fallback---while publishing real-time physical capability envelopes upward to ground semantic replanning. Closed-loop stability and safety are validated in CarSim co-simulation, including live open-weight LLM trials. Under inference stalls, visual hallucinations, and brake degradation, ChassisHarness eliminates vehicle spin-outs (0/60 versus 40.0%-70.0% without a harness), achieves collision-free, in-lane passage across all paired benchmarks where reactive safety filters drift off-lane, and remains non-intrusive on nominal dry asphalt.
