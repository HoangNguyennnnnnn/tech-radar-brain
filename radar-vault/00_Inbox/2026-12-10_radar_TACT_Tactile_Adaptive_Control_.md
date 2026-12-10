---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14276
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# TACT: Tactile Adaptive Control by Tuning Generative Noise for Dexterous Hands

> Nguồn: https://arxiv.org/abs/2612.14276 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14276v1 Announce Type: new 
Abstract: Dexterous hands could let robots handle everyday objects as humans do. Toward this goal, flow-matching policies are increasingly used to imitate dexterous skills from diverse demonstrations. However, when the load, friction, or fragility of an object changes beyond the demonstrations, even policies with tactile input often fail to adapt their grip force, since imitation alone cannot handle such changes. This paper introduces TACT, which adaptively controls the grip force of a flow-matching policy by tuning its initial noise. During training, each demonstration is paired with an initial noise whose component along a fixed force axis increases with its grip force. For an optimally trained policy, we prove that each value of this component commands a fixed quantile of the demonstrated grip forces, so moving the noise along this axis changes how firmly the hand grasps. During execution, TACT moves the noise along this axis toward the grip force that the load requires, in a closed loop with fingertip tactile feedback. With further real-time chunk interpolation, each correction takes effect within the current action chunk, so sudden load changes need not wait for the next policy inference. In simulation, on four tasks with unknown load, friction, and fragility, TACT keeps a stable grasp in 85.7% of episodes, against 57.3% to 73.0% for the same architecture trained with prevalent flow matching, tactile input, or a force condition. On a real hand, it succeeds in 81.3% of 80 trials across two tasks with unknown loads, against at most 51.3% for the baselines.
