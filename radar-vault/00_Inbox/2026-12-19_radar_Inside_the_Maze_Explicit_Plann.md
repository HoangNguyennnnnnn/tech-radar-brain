---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27870
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Inside the Maze: Explicit Planning Costs for Navigation Latent World Models

> Nguồn: https://arxiv.org/abs/2612.27870 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27870v1 Announce Type: new 
Abstract: Latent world models support visual planning by predicting and evaluating the consequences of candidate actions. In partially observed image-goal navigation, short imagined rollouts often end at intermediate viewpoints, whose latent similarity to the goal can misrepresent progress along the remaining route. We introduce NavLWM, a task-directed latent world model with a joint-embedding predictive architecture (JEPA). It jointly learns visual dynamics, remaining geodesic distance, and blocked-motion risk, and uses these costs to evaluate imagined action sequences. On 200 Gibson episodes, learning and planning with explicit distance costs increases arrival success from 40.5% to 62.5%. Incorporating blocked-motion prediction and its corresponding planning cost further raises success to 71.0% and reduces the blocked-action rate from 35.4% to 17.8%. Training and planning ablations further show benefits from jointly learning these costs with latent dynamics and combining them during action selection. These results establish the value of explicit costs for guiding progress through partially observed spaces.
