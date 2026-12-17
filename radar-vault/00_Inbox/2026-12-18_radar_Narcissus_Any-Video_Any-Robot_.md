---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.26114
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# Narcissus: Any-Video, Any-Robot Real-to-Sim for Sim-to-Real Agent Evolution

> Nguồn: https://arxiv.org/abs/2612.26114 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.26114v1 Announce Type: new 
Abstract: A visually convincing real-to-sim replay does not guarantee a controller will survive on physical hardware. For embodied agents, a digital twin pays off when it serves real-to-sim for sim-to-real--letting agents practice under realistic hardware quirks, deploy to the robot, and use real logs to refine the twin. We present Narcissus, an open-source framework for any-video, any-robot real-to-sim built for sim-to-real agent evolution. From ordinary robot video and known robot geometry (with joint or depth logs when available), Narcissus decouples fast physics from offline path-traced camera optics, unifies rigid bodies with elastic plush, cables, and thin sheets in one weld-free friction solver, and pairs a configurable hardware stress suite and autonomous recovery with real-feedback calibration. Across diverse tabletop, bimanual, mobile, and humanoid robots, Narcissus builds faithful twins where blind vision-language judges classify real and rendered frames near chance, an unmodified $\pi_{0.5}$ policy runs zero-shot, and a harness-equipped coding agent passes physics and visual checks that the base model fails unaided. On our bimanual YAM workstation, failure-driven rule evolution solves full-board tile assembly in simulation without weight updates, and calibrating once on a single physical mosaic transfers unmodified to five unseen layouts with zero safety halts or human resets, while zero-shot and one-shot real-to-sim baselines fail on hardware.
