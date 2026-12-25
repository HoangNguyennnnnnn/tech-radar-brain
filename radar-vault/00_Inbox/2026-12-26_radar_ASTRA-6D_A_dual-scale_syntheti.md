---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.40239
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# ASTRA-6D: A dual-scale synthetic and laboratory dataset for monocular and stereo spacecraft pose estimation

> Nguồn: https://arxiv.org/abs/2612.40239 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.40239v1 Announce Type: new 
Abstract: Public benchmarks for spacecraft pose estimation remain predominantly monocular or purely synthetic, leaving a shortage of open-source resources with calibrated real stereo imagery of physical non-cooperative targets. We present ASTRA-6D v1, an open-source dual-scale dataset releasing 77,476 core images (100,476 with extension), calibrated camera parameters, reference 6D poses, independent stereo-matched depth maps and three-dimensional spacecraft CAD models. At 1:5 scale, ASTRA-6D pairs 5,550 real laboratory stereo pairs with 6,000 synthetic stereo pairs under an identical stereo calibration across physical distances of 0.807-2.273 m (equivalent to 4.04-11.36 m at full scale in terms of apparent angular size), capturing fortyfold illuminance variation (500-20,000 lx) at fixed camera exposure alongside structural and surface differences between the non-cooperative physical mock-up and the nominal CAD model. At full scale, 50,776 monocular renders and 1,800 pose-matched stereo pairs along orbital trajectories compare deep-space black and Earth backgrounds at identical motion states. Benchmark evaluations at 50 mm and $5^\circ$ show that physics-motivated domain randomization unlocks a consistent 2.76-percentage-point stereo advantage over monocular estimation on real imagery, while twofold target-region enlargement raises distant laboratory pass rates from 22.65% to 70.97%. Across full-scale trajectories, estimates remain robust to Earth backgrounds throughout the training range, with failures confined to scale extrapolation at very close range.
