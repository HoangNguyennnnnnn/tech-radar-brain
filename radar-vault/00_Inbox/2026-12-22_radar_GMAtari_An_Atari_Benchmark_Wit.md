---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29626
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# GMAtari: An Atari Benchmark With Standardized Interface and Evaluation

> Nguồn: https://arxiv.org/abs/2612.29626 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29626v1 Announce Type: new 
Abstract: The Arcade Learning Environment (ALE) is a canonical environment for reinforcement learning research, with substantial work centered on 400k- and 200M-frame regimes. However, published results are often not directly comparable due to differences in environment configuration, training protocols, and statistical analysis. We introduce GMAtari, a benchmark designed to accelerate the development and reliable evaluation of algorithms that learn from a single stream of experience. We invert the conventional agent-environment relationship by introducing a standardized interface where the benchmark harness calls the agent and drives environment interaction. The harness is implemented in a single file with minimal software dependencies and ensures consistent environment interaction, logging, and scoring across agent implementations. We define single-game performance as the average reward per minute during learning, without separate testing phases. We aggregate performance across 32 Atari games using the geometric mean (GM), which weights proportional improvements equally across games and makes human normalization unnecessary. We compare six open-source reinforcement learning agents at 400k and 2M frames. We also show that, in our experiments, statistically reliable confidence intervals can often be obtained with as few as four independent runs per game. The benchmark is available at https://github.com/Keen-Technologies/atari_benchmark .
