---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14455
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# EXSM: A Compiled Physical Self-Model Framework for Embodied Foundation Models

> Nguồn: https://arxiv.org/abs/2612.14455 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14455v1 Announce Type: new 
Abstract: Generalist robot policies (VLAs and world-action models, WAMs) achieve broad semantic generalization yet rely on limited embodiment interfaces, such as per-robot indices, static URDF embeddings, or black-box adapters, that relearn mechanics from scratch, lose observability under stiff control, and conflate body changes with external forces. We present EXSM (Extended Self-Model), the first compiled physical self-model framework for embodied foundation models. EXSM compiles a typed, executable self-model from a robot's URDF, physical law library, and controller configuration, updates it online via joint body-world inference, and replaces both sides of a frozen host interface without target-robot retraining. Every quantity carries SI dimensions, uncertainty, provenance, and explicit power-port ownership (self, coupled, world) in under 0.21 ms/step. Across six frozen VLAs and WAMs (0.9B-7.67B) on held-out arms, EXSM cuts RMSE $4.0\times$--$5.4\times$ over EmbodiX, beats SplitAdapter, MIE, and 50-shot LoRA, and keeps zero wrong-body writes. Its 6.4M generative flow matches oracle servo calibration within 0.003 mm and outperforms physics under mismatch, while Go2, Crazyflie 2, and Allegro closed-loop runs verify floating-base generality.
