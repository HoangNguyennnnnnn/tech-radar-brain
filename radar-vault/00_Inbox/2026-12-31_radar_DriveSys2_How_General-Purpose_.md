---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.46665
published: "Wed, 30 Dec 2026 00:00:00 -0500"
---

# DriveSys$^2$: How General-Purpose Agents Share Control with Driving Models

> Nguồn: https://arxiv.org/abs/2612.46665 · 📅 Wed, 30 Dec 2026 00:00:00 -0500

arXiv:2612.46665v1 Announce Type: new 
Abstract: Recent advances in multimodal reasoning and tool use have spurred efforts to apply general-purpose agents directly to decision-making in the physical world. In autonomous driving, an agent may need to change a vehicle's path while retaining a trained driving model's ability to respond to traffic along it. We introduce DriveSys$^2$, a framework in which a System 2 agent decides which aspects of motion to control and which to leave to a frozen System 1 driving model. The model continues to react to new observations between agent decisions. Across three benchmarks, we evaluate DriveSys$^2$ with four System 2 agents and four frozen System 1 driving models. On Bench2Drive v0.0.3 (220 routes), GPT-6.3 Astra with SimLingo achieves a Driving Score of 96.96, preserving 147 of SimLingo's 150 successful routes and adding 55. On 193 routes, the agent uses full delegation, shared control, and takeover within the same drive. With DrivoR, the same agent raises HUGSIM HD-Score from 32.53 to 67.49. We also examine why the one-shot planning setting of NAVSIM v2 cannot capture how frontier agents use feedback to revise their plans during execution.
