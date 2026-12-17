---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.25945
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# LIBERO-Belt: Benchmarking Vision-Language-Action Models When the World Keeps Moving

> Nguồn: https://arxiv.org/abs/2612.25945 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.25945v1 Announce Type: new 
Abstract: In real-world robot deployment, objects are often in motion and the same task repeats, so a policy must act on targets that move. Existing tabletop benchmarks for vision-language-action models mostly run in worlds that hold still. We present LIBERO-Belt, a simulated benchmark that extends LIBERO along two time axes to measure where current models stand. Objects, or their goal container, ride a conveyor belt at controlled speeds, and multi-instance scenes demand repeated cycles under an instruction that does not state the count. Every policy runs as an asynchronous server and is charged its measured inference latency in simulated time. The evaluation of six general-purpose models, two-frame variants, and two models built for moving objects yields three findings. First, a second input frame is the largest single improvement we measure on two of the three models. Second, charged latency changes the ranking of the models. Third, no model generalizes far beyond its training range on either held-out axis. The public $\pi_{0.5}$, finetuned with two differenced-image channels and served on an optimized path, which we call $\pi_{\Delta}$, has the highest mean over the ten evaluation settings, 13.7 points above the strongest VLA baseline, the two-frame $\pi_{0.5}$, with the largest margins on held-out speeds and unseen repetition depths. On a real conveyor belt, $\pi_{\Delta}$ has the most successes of the five deployed policies.
