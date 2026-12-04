---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03471
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Simulate, Render, Measure: A Video Generation Agent That Measures Its Own Physics

> Nguồn: https://arxiv.org/abs/2612.03471 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03471v1 Announce Type: new 
Abstract: Video generators can render a convincing bouncing ball, but its motion rarely follows the prompt. Recent agents simulate the motion first and have a generator render it, but none checks the delivered video against its simulation, and the generator can drift from it. We introduce PhysVideo, an agent that also measures acceleration, period and rebound ratio in each generated video and reconciles them with its own simulation. Where the two disagree, it repairs a wrong program by simulating again, at no generator cost, and a drifted render with one more generator call. Every delivered video comes with a physics bill that lists the requested, simulated and measured values. To test it, we build PhysSpec, 600 rigid-body tasks with simulated reference outcomes. On a sealed split of 300 tasks, PhysVideo passes 86.3% (55.7% under a verified check), while text-to-video generation reaches 1.6% when a vision-language model picks the best of eight samples. The verified check requires a correct program and a video whose tracked motion follows the simulation recorded in its bill. With each of five planners, PhysVideo passes 11.6 to 17.9 points more single-event tasks under an independent measurer than an agent that checks only the simulation. It uses 1.3 to 2.7 generator calls instead of eight. Verifiable outcomes also pick better renders than learned judges and train a better open planner than a judge's filter.
