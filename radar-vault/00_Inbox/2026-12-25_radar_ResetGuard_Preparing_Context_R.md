---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.38133
published: "Thu, 24 Dec 2026 00:00:00 -0500"
---

# ResetGuard: Preparing Context Resets Ahead of Demand in On-Device Streaming Vision-Language Navigation

> Nguồn: https://arxiv.org/abs/2612.38133 · 📅 Thu, 24 Dec 2026 00:00:00 -0500

arXiv:2612.38133v1 Announce Type: new 
Abstract: A streaming vision-language navigation policy can meet its average decision budget yet stall whenever it reconstructs bounded context. ResetGuard's Exact lifecycle reuses visual features by observation identity without retraining. Its Early lifecycle prepares the deterministic reset prefix in isolated future key-value state. Preparation resumes between transformer blocks on the live worker, and only a complete plan matching the reset request activates. Across two official StreamVLN checkpoints and 32- and 64-step resets, both match the actions and generated tokens of full recomputation on common inputs. On a Jetson AGX Orin, the benchmark checkpoint's 32-step reset round trip falls from 2.1 s to 0.51 s. The eight-decision cycle shortens by 21.1% at the deployment ROS boundary and 28.7% at the benchmark request boundary. At an 800 ms decision period, the primary 88-episode closed-loop study records a rise in design-weighted success from 11.31% to 17.46%, with late responses falling from 55.4% to 4.1%. Within each of the three controller settings, Early records the highest or tied-highest success count and the lowest late-response rate. ResetGuard recovers decision time by coordinating predictable reconstruction with live service.
