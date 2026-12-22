---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30283
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# CrossMemVLA: Anchor-Event Memory Coupling for Vision-Language-Action Models

> Nguồn: https://arxiv.org/abs/2612.30283 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30283v1 Announce Type: new 
Abstract: In long-horizon manipulation, task-relevant visual cues may disappear from view, while similar observations can correspond to different execution stages, requiring robots to recover historical visual evidence and infer task progress from past events. These two processes are interdependent: task progress determines which historical visual evidence is relevant, while that visual evidence, in turn, helps resolve ambiguities in progress inference. Jointly addressing visual evidence retrieval and task progress estimation under a limited memory budget therefore poses a key challenge. To address this challenge, we introduce CrossMemVLA, a sparse predictive memory framework that augments pretrained vision-language-action (VLA) models through anchor-event memory coupling. Visual anchor memory jointly learns keyframe selection and compact visual encoding, storing local candidate features paired with summaries of their source frames. Semantic event memory represents execution history as phase-status records and combines this history with current observations to construct progress-aware queries. The coupling mechanism is bidirectional: progress-aware queries guide dynamic selection of relevant local features within stored anchors, while selected visual evidence is fused with event history for current event recognition and multi-horizon future event prediction. Shared visual evidence and event prediction distributions jointly condition VLA action generation through bounded-length prefixes. Across 17 tasks in RMBench and RoboTwin-MeM, CrossMemVLA achieves mean success rates of 83.2% and 84.0%, respectively, outperforming the corresponding EventVLA configurations by 15.4 and 8.8 percentage points. On three real-robot tasks, CrossMemVLA achieves 70.7% mean success, compared with 1.3% for $\pi_{0.5}$ and 44.0% for EventVLA on the same bimanual platform.
