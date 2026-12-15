---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18007
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# {\sigma}-Shift: Rethinking Flow Initialization for One-Step Action Generation in World-Action Models

> Nguồn: https://arxiv.org/abs/2612.18007 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18007v1 Announce Type: new 
Abstract: Recent flow-based world-action models (WAMs) couple predictive visual representations with flow-matching action experts for robotic manipulation. Nevertheless, their iterative action generation demands multiple forward passes, causing high latency. To reduce this cost, existing approaches explore training-based or training-free one-step generation, with the latter adopting Gaussian or history-informed sources but still querying the frozen action expert at the full-noise endpoint. This shared endpoint suffers from Terminal Singularity: effective supervision vanishes toward the endpoint in the evaluated WAMs, while the ideal Gaussian one-step mapping becomes independent of its initial source. To this end, we propose {\sigma}-Shift, a training-free framework that shifts one-step prediction to interior noise levels, where effective supervision remains non-vanishing and the ideal flow retains source dependence. Specifically, {\sigma}-Shift constructs an action-structured prior through arm motion extrapolation and an equal-likelihood gripper center, mitigating temporal lag and no-transition bias in reused actions. It then evaluates the prior at two interior levels and selects between the resulting candidates using a noise-aware trust criterion. Without extra training, {\sigma}-Shift serves as a plug-and-play inference module for existing WAMs. Extensive experiments on simulated and real-world manipulation tasks demonstrate the effectiveness and efficiency of {\sigma}-Shift.
