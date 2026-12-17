---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23708
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# PRED: Proprioception-Aware Event-Stream Decomposition for Independently Moving Objects Segmentation and Forecasting on Humanoids

> Nguồn: https://arxiv.org/abs/2612.23708 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23708v1 Announce Type: new 
Abstract: As humanoids begin working among people, they must detect and anticipate whatever moves around them, and event cameras offer the microsecond resolution to do so. Yet when a humanoid walks, most events come from its own motion. Event-only methods must infer this motion from the very events they segment and cannot foresee how it will continue. The robot, however, already measures this motion with joint and inertial sensors and issues the commands that will move it next. We present Proprioception-Aware Event-Stream Decomposition (PRED), which lets this proprioception explain the events the robot causes and learns only the rest. From these measurements, PRED renders ego-motion flow, a body mask, and motion-compensated events, then segments background, robot body, and independently moving objects (IMOs). It forecasts the masks up to 100 ms ahead by adding a bounded learned residual to the displacement induced by the robot's predicted motion. On two simulated humanoids, PRED improves object recall by 3.5 to 5.6 points over the same network without proprioception, in both segmentation and 100 ms forecasts. On a physical humanoid, without fine-tuning, proprioception cuts false IMO detections during walking sixfold, from 4.2% to 0.7% of pixels. Code and benchmark will be released.
