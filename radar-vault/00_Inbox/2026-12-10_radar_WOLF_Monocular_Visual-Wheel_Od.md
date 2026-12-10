---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14306
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# WOLF: Monocular Visual-Wheel Odometry with SE(3)-Lifted Wheel Motion using Foundation Model-based Ground Surface Estimation

> Nguồn: https://arxiv.org/abs/2612.14306 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14306v1 Announce Type: new 
Abstract: Wheel encoders provide ground vehicles with direct measurement of forward travel and yaw, but not of roll and pitch. This missing rotation accumulates as vertical drift when the supporting-surface orientation changes along the path. However, existing methods rely on an assumed or trajectory-derived surface rather than a measured one. In both cases, the wheel integration ignores the terrain the vehicle traverses, and the vertical drift remains. To tackle this limitation, we present WOLF, a monocular visual-wheel odometry system that incorporates the observed ground surface into wheel preintegration. A monocular metric-depth foundation model provides a ground observation at each keyframe. WOLF represents these observations as a ground-normal field along the traveled path and uses its path derivative to lift each SE(2) wheel increment to SE(3). In controlled comparisons using the same frontend and estimator,WOLF reduces the mean RPEz by 18.3% on the Complex Urban urban subset, relative to the best alternative configurations. Across two public datasets, it also achieves the lowest translational error among the evaluated VIO and VIWO systems while operating in real time. The source code is available at https://github.com/Hyunho111/WOLF.
