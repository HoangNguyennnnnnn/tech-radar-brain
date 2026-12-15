---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18078
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# SCOUT: A Robot-Aware Deployment Framework for Open-Vocabulary Detection on Resource-Constrained Mobile Robots

> Nguồn: https://arxiv.org/abs/2612.18078 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18078v1 Announce Type: new 
Abstract: Open-vocabulary detectors (OVDs) promise language-specified object search on mobile robots, but benchmark accuracy alone does not determine whether a model can close the perception-navigation loop on embedded hardware. We present SCOUT, a robot-aware deployment framework and evaluation protocol that couples three gates into a deploy/reject decision: open-vocabulary benchmark performance, embedded runtime/resource feasibility, and closed-loop robot behavior. The embedded gate measures the physical consequences of perception through detector rate, latency tails, resource use, and perception gap, the distance traveled between semantic updates. SCOUT is instantiated on an AgileX LIMO object-search stack combining RGB-D perception, target localization, exploration, and recovery behaviors. Across benchmarks, Unity indoor simulation, Jetson Orin Nano profiling, and 40 real-robot trials on the AgileX Simulation Table over four object classes, we find that transformer compression that preserves benchmark performance does not imply deployability: OWLv2/OWL-style FP32 and 10-layer FP16 variants run at 0.32-0.39 Hz on the robot, producing 0.52-0.63 m perception gaps at 0.2 m/s. By contrast, YOLO-World-S FP16 reaches 6.67 Hz with 136.9 ms p95 latency and a 3.0 cm perception gap, making it the only evaluated configuration that satisfies the robot-derived physical deployment gate (5 Hz/200 ms). The real-robot trials separate semantic deployability from navigation robustness: for the configuration that passes SCOUT's gate, residual failures are dominated by collision, immobilization, and timeout events rather than semantic false-goal selection. These results show that OVD deployment for mobile robots is a robot-level co-design problem: model selection must account for perception gap, latency tails, resource envelopes, and downstream navigation failures rather than benchmark accuracy alone.
