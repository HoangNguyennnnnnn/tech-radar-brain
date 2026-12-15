---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19749
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# LRTI: Latent Real-Time Iteration for Per-Step Feedback in World-Model Planning

> Nguồn: https://arxiv.org/abs/2612.19749 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19749v1 Announce Type: new 
Abstract: Searches with image world models are expensive, so many planners execute several actions between searches without visual feedback. We present latent real-time iteration (LRTI), an execution layer for frozen image world models that predict in action blocks. At every step between two searches, LRTI encodes the newest image and updates the remaining plan with one Gauss-Newton iteration, so later actions collect several corrections before they are executed. It uses only forward rollouts, without backpropagation or retraining, and attaches to existing planners. On LeWM's evaluation tasks in four simulated scenes, under action noise, pushes and a constant action bias, LRTI raises mean task success from 69% to 83%, averaged over five world models, ours and four public ones, each with one planner. With our model and planner it rises from 79% to 91%, against 87% when the same correction is applied only every 5 steps (1 block). In this setting, a search every 25 steps with LRTI reaches 91.0%, against 90.8% for a shrinking-horizon search at every step with about 14 times as many model calls.
