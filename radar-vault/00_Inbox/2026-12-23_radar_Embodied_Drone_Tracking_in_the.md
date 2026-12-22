---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31889
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Embodied Drone Tracking in the Wild: Benchmark and Baseline

> Nguồn: https://arxiv.org/abs/2612.31889 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31889v1 Announce Type: new 
Abstract: Embodied drone tracking requires a drone agent to follow a moving target while actively controlling its viewpoint and avoiding obstacles. Drones offer broad views and flexible altitude adjustment, yet target motion and interrupted visibility make this perception-control coupling challenging. Existing benchmarks provide limited coverage of substantial target elevation changes and complex occlusions. We introduce the Embodied Drone Tracking Benchmark (EDT-Bench), built on UnrealZoo to address this gap. It supports language, point, bounding box, mask, and template initialization across diverse environments. Across 96 scenes, EDT-Bench contains 4,496 expert--perturbed pairs and 1,024 test reference flights, totaling 10,016 trajectories and 2,078,438 frames. We further propose EDT, a baseline built on frozen SAM2 representations. Its action head uses spatial features and compressed memory to predict waypoints, supervised by relative pose and velocity. A unified closed-loop protocol tests robustness at varying difficulty, including long occlusions, and generalization across scenes and target categories. In the matched box-prompt comparison, EDT outperforms the baselines on all four metrics, reaching 67.68% success. Together, EDT-Bench and EDT offer training and evaluation resources alongside a reference baseline for multi-prompt embodied drone tracking under diverse targets and complex scenarios.
