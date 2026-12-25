---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.40783
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# Obs2Act: Co-Evolving Reusable Tools and Task Experience from Structured Execution Feedback

> Nguồn: https://arxiv.org/abs/2612.40783 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.40783v1 Announce Type: new 
Abstract: Reusing execution experience is valuable in embodied manipulation because it lets agents improve across episodes without exploring from scratch. However, existing agentic methods mostly summarize past trajectories as text while keeping sensing and control primitives fixed, leaving agents unable to compute 3D geometry or contact criteria across vision, tactile, and force feedback. In long-horizon manipulation, raw multi-turn visual logs also inflate context and obscure whether failures stem from upstream planning errors or local perceptual defects. Here we present Obs2Act, a co-evolution framework that separates execution experience by function into a text memory for task strategies and validated, self-checking executable tools for perception. During execution, a shared Blackboard records the goal, key observations, decision, actions, and verification outcome of each subtask, forwarding compact state cues instead of multi-image histories. After each episode, a retrospective review traces across these records to distill planning shortfalls into text lessons and guide a tool maker to consolidate or repair perception tools. Across three real-robot tasks, three co-evolution rounds improve overall success by 40 percentage points and reduce amortized tokens per successful trial by 44.3% over a text-memory baseline. Once frozen, the evolved stores maintain robustness under camera and object shifts, transfer zero-shot to unseen visuotactile tasks, and raise Qwen3.8 Flash Next success by 60 percentage points on contact-rich insertion. Furthermore, structured Blackboard handoff reduces context input tokens by over 80% without losing failure-attribution or occluded-state accuracy. These findings indicate that coupling symbolic strategic memory with programmatic perception allows embodied agents to accumulate and generalize manipulation skills without parameter updates.
