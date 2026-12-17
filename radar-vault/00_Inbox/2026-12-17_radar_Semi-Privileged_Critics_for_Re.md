---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23433
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Semi-Privileged Critics for Real-World RL

> Nguồn: https://arxiv.org/abs/2612.23433 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23433v1 Announce Type: new 
Abstract: We introduce RL with Semi-Privileged Critics (SPC), which uses a frontier Vision-Language Model not only to assign intermediate rewards, but also to supply asymmetric state conditioning for critic learning in real-world off-policy reinforcement learning. SPC proposes to use frontier VLMs to extract two signals for the critic: (i) binary intermediate rewards upon verified subtask completions, and (ii) text-based high-level state attributes relevant to task-progress that are appended exclusively to the critic input. Intermediate rewards simplify credit assignment by shortening the horizons over which TD learning must bootstrap, while the state attributes simplify value estimation by supplying features that the critic would, otherwise, have to learn in latent space by predicting TD targets from raw observations. We find that this semi-privileged information substantially improves real-world RL. Across a suite of long-horizon, contact-rich manipulation tasks: including loading dishes into a dishrack, extracting credit cards from thin card holders, installing phones into protective cases, cleaning up a table, and unscrewing bottle caps, SPC improves success rates and increases execution throughput by 2.64x on average. Additional details and videos can be found at https://spc-rl.github.io
