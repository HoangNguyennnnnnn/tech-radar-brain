---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27860
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Lessons, Not Gradients: Experience-Driven Learning for Robotic Agents

> Nguồn: https://arxiv.org/abs/2612.27860 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27860v1 Announce Type: new 
Abstract: Adapting robotic policies to unfamiliar tasks through fine tuning requires additional training and task-specific robot data collection. Agentic robot policies can avoid task-specific training by using frozen foundation models to generate ac tions or executable control programs at inference time. How ever, adaptation through self-exploration can still require re peated robot-environment interactions. These challenges mo tivate learning mechanisms that reuse past experience to as sist decisions on new tasks. In this work, we introduce an experience-driven learning framework that develops gen eralizable strategies and accumulates reusable knowledge through task-directed self-exploration and self-reflection. Us ing a frozen vision-language model, our framework enables the agent to reflect on past observations, actions, and out comes, extract high-level insights from successes and fail ures and consolidate them to guide future decision-making, action selection and recovery. We further investigate in context learning from video demonstrations to reduce the robot-environment interactions required for adaptation to new tasks. On RoboDojo, our framework improves weighted av erage task score by 5.8 points over PyRUA-Lean. Task per formance improves as experience accumulates through itera tive interaction, with video demonstrations providing an addi tional gain of 10.15 points after five in-context learning iter ations compared with learning from interaction alone, while model parameters remain fixed.
