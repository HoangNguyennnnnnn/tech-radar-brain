---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17563
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Keeping Features in View: Interval-Certified Visibility and Convergence of Hybrid Visual Servoing Under Sampled-Data Control

> Nguồn: https://arxiv.org/abs/2612.17563 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17563v1 Announce Type: new 
Abstract: Hybrid visual servoing blends an image-point error with a pose error so that the features stay in view while the camera follows a direct path. The blending weight is usually tuned by hand, and its effect on visibility between controller updates is rarely verified. This paper analyzes a scalar-weighted hybrid law and certifies prescribed weight schedules under sampled-data execution, assuming exact pose feedback unless stated. On a standard four-point benchmark, interval methods verify a connected branch of undesired, exponentially stable equilibria for squared image-to-pose weight ratios from about 9,615 to 10,000, so a positive pose weight alone does not ensure convergence. For a 20 ms hold of the pose-chart velocity, interval propagation then proves that a three-phase schedule with ratios 50, 0 and 25 keeps every feature strictly inside the image throughout each hold and enters a contracting terminal ball within 4.08 s. The proof covers small initial pose sets around ten starts placed 0.002 normalized units from the image border. The same method certifies a choice among weight routes at the first update and transfers to a planar target, where all 12 attempted routes certify from four starts. Under bounded additive pose-estimation error, the terminal ball remains invariant with an ultimate bound of 12.5 times the error norm. In simulations with a held camera twist, pixel noise, estimated pose and latency, the certified weight sequences kept every feature in view from all starts, whereas pose-based, 2.5D and switched baselines lost features from the border starts.
