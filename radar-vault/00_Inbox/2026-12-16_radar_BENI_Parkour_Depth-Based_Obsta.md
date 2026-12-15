---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19655
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# BENI Parkour: Depth-Based Obstacle Crossing for a Wheel-Legged Robot

> Nguồn: https://arxiv.org/abs/2612.19655 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19655v1 Announce Type: new 
Abstract: Parkour requires a robot to perceive each obstacle ahead and to select the right skill at the right time. We study this problem on BENI, a small wheel-legged robot that crosses simulated lanes of four to six mixed obstacles from an 80x60 depth image and its body state. Two low-level skills stay frozen, the OpenBeni jump policy and a crawl policy that we fine-tune from it, and a high-level controller decides how fast to drive, how low to carry the body, and when to jump. We build this controller in two ways. A recurrent RL policy, trained with PPO through a single-obstacle curriculum and then on mixed lanes, reaches the goal in 78% of the episodes on its training lanes and in 68% on held-out lanes. A prompted language model with the same observation and no training, Claude Opus 5.5, reaches the goal in 22 of 32 identical held-out episodes against 21 for the RL policy; however, the two fail in different places, the LLM controller runs about 12 times slower than real time, and smaller models fail on most lanes.
