---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03548
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# From World Dynamics to Task Progress: Task-State World Models for Embodied Decision-Making

> Nguồn: https://arxiv.org/abs/2612.03548 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03548v1 Announce Type: new 
Abstract: Long-horizon embodied tasks require effective action selection and reliable task-completion assessment. Existing methods based on multimodal large language models (MLLMs) make decisions from instructions and interaction histories, but typically lack explicit modeling of task-progress dynamics, limiting reliable completion assessment and termination. Environment-centric world models predict environmental changes, yet environmental dynamics are not equivalent to task progress, and such predictions alone are insufficient to determine task completion. To this end, we propose World Dynamics to Task Progress (W2P), a task-state-driven framework for reliable embodied decision-making. We formulate task progress as an instruction-conditioned latent dynamical process driven by observations and executed actions. A Task-State World Model maintains an evolving task state and predicts subsequent states conditioned on actions, providing temporal evidence for completion assessment and action selection. To combine this evidence with current scene semantics, we introduce a Dual-Evidence Decision Fusion module that injects task-state evidence into MLLM representations and fuses the two sources using differentiated strategies for termination decisions and candidate action selection. We further introduce Trajectory-Guided Curriculum Learning, which first learns from successful and never-complete trajectories, then emphasizes missed stopping opportunities, and finally jointly optimizes action selection and decision fusion. Experiments demonstrate state-of-the-art performance on CVDN, R2R, REVERIE, and ScanQA, as well as generalization gains on EmbodiedBench and VSI-Bench.
