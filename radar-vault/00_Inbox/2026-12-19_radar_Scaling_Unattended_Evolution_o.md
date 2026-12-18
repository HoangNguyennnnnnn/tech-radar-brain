---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27471
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Scaling Unattended Evolution of Robot-Use Agents in the Real World

> Nguồn: https://arxiv.org/abs/2612.27471 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27471v1 Announce Type: new 
Abstract: Robot-use agents (RUAs) control robots by building and refining programmatic tools and distilling skills from experience, offering a path to continual self-improvement without retraining. In the real world, however, self-evolution faces four bottlenecks: manual scene resets, a single agent overloaded with planning and execution, inference latency that stalls the robot, and synchronous reflection that pauses execution while relying on the acting agent's limited memory. We present COHERE, where an Executor and a Resetter, each with a dedicated planner as System 2, issue anonymized subgoals to a shared System 1 agent on a pipelined, low-latency runtime. Operating through the same System 1, the Resetter arranges scenes, removing human resets while turning restoration into practice. Additionally, COHERE separates reflection from manipulation through an asynchronous Writer-Reviewer loop in the background. By analyzing full episode traces beyond what any acting agent retains in memory, these dedicated agents systematically identify recurring failure modes and inefficiencies to produce targeted, validated skills and composite tools. By separating manipulation strategies from embodiment-specific control, COHERE allows robots with different arm designs to share and build on one another's experience. COHERE operated five robots for over 200 robot-hours and 311 episodes with zero human intervention. Agents on other embodiments consulted 44 of the 51 evolved skills and executed 29 of the 33 evolved tools. With the evolved library, fresh agents completed demanding tasks approaching the hardware limits of bimanual parallel-jaw grippers. Demonstrations are availale at https://hydrofoooil.github.io/COHERE/
