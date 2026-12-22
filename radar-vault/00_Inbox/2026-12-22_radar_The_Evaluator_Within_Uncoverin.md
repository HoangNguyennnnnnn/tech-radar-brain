---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30320
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# The Evaluator Within: Uncovering Emergent Self-Evaluation in Embodied Models

> Nguồn: https://arxiv.org/abs/2612.30320 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30320v1 Announce Type: new 
Abstract: How much does an embodied model reveal about its own execution reliability through the actions it generates? Recent work demonstrates the promise of intrinsic self-evaluation, but its measured effectiveness depends on how action predictions are converted into execution-level scores. We investigate whether conventional scoring underestimates this capability and identify the choices that better expose the underlying reliability evidence. We present an empirical reassessment of intrinsic self-evaluation across autoregressive and diffusion- or flow-based embodied models. On the same recorded executions, we examine how token selection, action-prediction alignment, normalization, and temporal aggregation affect two intrinsic signals: action-token confidence and consistency between successive action chunks. We find that these choices can substantially change how well the signals distinguish successful from failed executions. Guided by this analysis, we construct simple scores that convert outputs already produced during action generation into execution-level scores, without auxiliary detector training, additional action samples, or labeled target-task calibration. Experiments on LIBERO-Reflect and LIBERO-Plus, supplemented by real-world manipulation, demonstrate that intrinsic self-evaluation can be stronger than conventional scoring suggests.
