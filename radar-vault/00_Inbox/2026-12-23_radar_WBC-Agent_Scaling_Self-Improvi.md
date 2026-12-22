---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32725
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control

> Nguồn: https://arxiv.org/abs/2612.32725 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32725v1 Announce Type: new 
Abstract: Scaling autonomous self-improvement offers a path toward general-purpose humanoids whose capabilities continually expand through experience. Existing agentic frameworks developed primarily for robotic manipulation struggle to bridge the gap between agent reasoning and the real-time, high-dimensional demands of whole-body control. We introduce WBC-Agent, a framework for scaling humanoid self-improvement through open-ended exploration. A Skill Development Agent uses simulation feedback to develop and refine skill programs that selectively specify body-part goals, while a promptable whole-body foundation policy provides real-time coordination. The evolving skill library guides an Exploration Agent to generate new learning challenges, simulation environments, and success criteria for the Skill Development Agent. To deploy these skills in the real world, we propose Agentic Grounding, in which a Grounding Agent iteratively adapts privileged-state skill programs to perception-based execution using simulation feedback. We also explore Program-to-Policy Distillation, using skill programs to generate data for training deployable policies. To evaluate the agents' evolving capabilities, we build WBC-Bench, a comprehensive benchmark spanning whole-body locomotion and manipulation, including tasks that require long-horizon reasoning. Over 1,300 agent-hours of self-improvement, WBC-Agent acquires around 200 individual and long-horizon skills. Real-world demonstrations on a Unitree G1 illustrate perception-based execution of whole-body skills and long-horizon tasks.
