---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17692
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Fast-MOSAIC: Parallel Skill-Centric Manipulation Planning via Non-Sequential Search

> Nguồn: https://arxiv.org/abs/2612.17692 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17692v1 Announce Type: new 
Abstract: Composing diverse skills enables robots to solve long-horizon manipulation tasks. Yet planning such compositions is computationally expensive, as it requires searching a vast space of parameterized skill sequences while evaluating candidate skills with a high-fidelity world model, such as a physics simulator. This leads to prohibitively long planning times, which limits the use of skill planners in online deployment. We introduce Fast-MOSAIC, a parallel skill-centric planner that distributes these evaluations asynchronously across many workers. The key insight is that in non-sequential planning, as in MOSAIC and its variant Lazy-MOSAIC, different parts of a plan can be evaluated without waiting for one another. In sequential planning, each skill starts from a state that earlier skills produce, so a plan of L skills needs L evaluations in sequence, however many workers are available. In non-sequential planning, generators can produce behaviors from sampled states and connectors link them, so the number of evaluations in sequence need not grow with L, and added workers can shorten planning time even on long horizons. Exploiting this structure, Fast-MOSAIC decouples plan construction from skill evaluation to sample skills, evaluate them, and validate candidate plans in parallel. On simulated cluttered manipulation tasks, Fast-MOSAIC achieves significant speedups over baselines while solving more tasks, often reducing planning time from dozens or hundreds of seconds to a few seconds. On a physical robot, this enables online full-horizon planning and replanning during execution in response to perception updates. Visit https://skill-mosaic.github.io/.
