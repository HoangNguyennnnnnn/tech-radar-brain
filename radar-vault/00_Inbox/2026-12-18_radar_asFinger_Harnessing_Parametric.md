---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.26141
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# asFinger: Harnessing Parametric Design for Robot Learning with A Simple Finger

> Nguồn: https://arxiv.org/abs/2612.26141 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.26141v1 Announce Type: new 
Abstract: Robots are usually developed in a line, which we call Build-then-Learning: a mechanism is designed, fabricated, and a simulation model is built by hand; only then are policies learned. We propose Design-to-Learning (D2L). The system is designed once, as a parametric description. From this description we generate, within seconds, three consistent assets: a mesh that is both printed and simulated, an MJCF model for learning, and an editable CAD model with its full edit history for manufacturing. Learning and fabrication then run in parallel, and both send their results back to the description. The description, its generators, its rules, and these feedback loops form a harness for the design: with an idea in hand, we design the system, specify the intent, build feedback loops, and test the idea within hours.
We study D2L on the simplest end-effector, a finger with zero degrees of freedom that carries a phone as its camera and a high-density tactile skin on its tip; we call it asFinger. The same finger mounts on different robots and on a hand-held grip, so a person and a robot use the same tool. Trained policies in simulation chose the finger's camera before anything was printed, and one operator recorded 590 real demonstrations of flipping a cube in 78 minutes. Policies trained on these demonstrations use the tactile skin during contact, when the finger hides the contact from its own camera: on the real arm, touch raises the share of successful flips from 54% to 64% and halves the attempts in which the finger misses the cube.
