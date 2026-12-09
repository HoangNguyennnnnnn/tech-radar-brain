---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.11841
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# StateWAM: Persistent World State for World Action Models

> Nguồn: https://arxiv.org/abs/2612.11841 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.11841v1 Announce Type: new 
Abstract: World action models (WAMs) couple future observation prediction with action generation, yet this predictive capability does not by itself maintain a world state across decisions. Under partial observability, reliable manipulation requires both updating spatial evidence as the scene changes and retaining historical context relevant to task progress. We introduce StateWAM, a framework for world-state-action modeling through complementary state evolution and state retention. For state evolution, Geometry-Grounded State Updating lifts visual features into a shared 3D voxel grid, fuses observations across views and time, and revises stale evidence using visibility cues. For state retention, Local-Global State Recalling preserves compact, proprioception-conditioned snapshots spanning recent and key historical states. The resulting spatial and temporal state tokens jointly condition video-action generation. A training-only State-to-World Prediction module directly supervises state representations through current and future multi-view latent alignment, without decoder overhead at inference. StateWAM exceeds X-WAM by up to 24.3 percentage points under zero-shot all-view blackouts and achieves 68.5% success on real-world long-horizon tasks, a gain of 42.5 percentage points. It also attains 74.1% success on RMBench and 93.6% / 93.1% under the Clean/Random settings of RoboTwin 2.0, demonstrating the effectiveness of persistent world-state conditioning across memory-dependent and standard manipulation tasks.
