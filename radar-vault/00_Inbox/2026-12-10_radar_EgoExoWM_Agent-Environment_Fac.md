---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.13857
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# EgoExoWM: Agent-Environment Factorization for World Models

> Nguồn: https://arxiv.org/abs/2612.13857 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.13857v1 Announce Type: new 
Abstract: World models learn system dynamics from observation, typically by training large networks to predict future states from the current state and actions. Most natural systems, however, split into an agent (ego) and the environment (exo) it acts on, such as a robot arm manipulating objects on a table. The full system may be high-dimensional and noisy, but the agent itself is low-dimensional and well defined, and its motion follows well-known deterministic equations. As such, learning the agent's dynamics from data spends capacity on a solved problem. We, therefore, propose EgoExoWM, a world model in which the agent predicts its own future states with a minimal analytical ego model, and these predictions condition a learned model that captures the agent-environment interaction. We show that this reduces the complexity of the dynamics the overall model must learn, so it needs significantly fewer parameters. In fact, on the OGBench Cube and Scene robotic tasks, EgoExoWM outperforms established baselines by 13 percentage points with roughly a third of their predictor parameters. Beyond saving compute, its ego model lets EgoExoWM adapt to changes in the agent, such as controller gains and frequencies, with minimal performance drop. Project Page: https://raktimgg.github.io/egoexowm-website/
