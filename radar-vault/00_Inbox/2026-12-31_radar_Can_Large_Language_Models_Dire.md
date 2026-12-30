---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.45610
published: "Wed, 30 Dec 2026 00:00:00 -0500"
---

# Can Large Language Models Directly Construct Neural Robot Policies?

> Nguồn: https://arxiv.org/abs/2612.45610 · 📅 Wed, 30 Dec 2026 00:00:00 -0500

arXiv:2612.45610v1 Announce Type: new 
Abstract: Can pretrained large language models (LLMs) use their computational knowledge to directly construct smaller neural policies that independently perform multiple robotic manipulation tasks? We introduce LAW (LLM Authors Weights), a method for constructing neural policies through weight-space programming (WSP). Given task instructions, admissible policy inputs, and access to a development environment, an LLM designs a network architecture and sets its parameters directly or through explicit rules. The LLM iteratively refines both using closed-loop execution traces, without gradient-based policy training. Our analysis examines when a Transformer can represent this mapping and how task information requirements, the value of feedback, and the information a policy retains affect the feasibility of direct construction. We evaluate policies constructed by several LLMs on all 40 LIBERO tasks. On the official LIBERO benchmark, the best artificial neural network (ANN) and spiking neural network (SNN) policies achieve average success rates of 91.60% and 94.25%, respectively. Each policy uses a single set of frozen parameters across all tasks and requires no LLM at inference time. On LIBERO-Plus, although the best policies degrade under changed viewpoints and instructions, they tolerate new object layouts and robot initial states. Selected gradient updates and rollout-based tuning of eight control weights further raise the ANN to 96.15%, whereas training all its control weights on demonstrations lowers success.
