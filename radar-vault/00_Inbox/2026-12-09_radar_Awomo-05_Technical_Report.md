---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.11741
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Awomo-0.5 Technical Report

> Nguồn: https://arxiv.org/abs/2612.11741 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.11741v1 Announce Type: new 
Abstract: We introduce Awomo-0.5, a world action modeling framework that adapts pretrained visual generators to robot control. Our primary model, Awomo-0.5I, represents robot actions as image-like patches and jointly generates a future image and an action chunk, reusing the image transformer's input and output patch projections. We also study Awomo-0.5V, a video-based variant that jointly generates future video and actions through a learned action interface. Both models are pretrained on over 36000 hours of real-robot trajectories, simulated demonstrations, public and in-house egocentric video, and UMI recordings, and our training data is organized around atomic skill families. A unified action representation and source-specific validity masks enable joint training across embodiments while retaining visual supervision from data without action labels. We further introduce the Real-World Atomic Skill Benchmark on Piper, designed to assess transfer from atomic-task supervision to unseen conditions and held-out skill compositions. Evaluation spans five simulation benchmarks and this real-world benchmark. Awomo-0.5I achieves a 95.9% category mean on LIBERO-Plus, 64.4% overall success on RoboCasa365, and 79.7% overall success across 69 real-world evaluation entries. With Piper adaptation using only atomic-task demonstrations, it succeeds on five of six held-out compositional entries (83.3%). These results support direct reuse of image-generation interfaces for robot action learning and demonstrate skill composition in the evaluated real-world tasks.
