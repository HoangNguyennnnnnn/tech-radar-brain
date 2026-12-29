---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2607.14166
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# Stop Means Stop: Measuring and Repairing the Enforcement Gap in Agent-Framework Control Primitives

> Nguồn: https://arxiv.org/abs/2607.14166 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2607.14166v4 Announce Type: replace 
Abstract: Agent frameworks ship control primitives (human-in-the-loop approval, cancellation, and timeouts) that operators trust as a barrier: while a run is paused, canceled, or timed out, no gated side effect reaches the world. We measure whether the shipped primitives enforce this barrier, and in six open-source frameworks they do not. Model-free probes isolate a sibling leak: an approval gate suspends only its own branch, so a sibling's effect executes during the pause. It appears in every framework with a pre-execution gate (four independent designs plus the Node port of one). The probes also confirm replay double-execution, cancellation orphans, and timeout zombies. The hazard is reachable. Frontier models emit the triggering plan shape in up to 14% of runs on authored multi-effect tasks, and live models driving an unmodified framework leak in 215 of 1,200 runs; a 13-incident public corpus corroborates the replay and cancellation failures. On naturalistic benchmark episodes, models mostly serialize, so the gap is latent rather than frequent. We repair it with SoundGate, an external Rust reference monitor at the tool boundary that holds gated effects until a decision, makes rejections final, deduplicates replays, and fences canceled runs, under an explicit complete-mediation contract. A model of its admission core is mechanically verified (Verus, TLA+/TLC, TLAPS) and linked to the deployed code by differential testing. SoundGate blocks every measured violation on all six frameworks while releasing approved effects, at about 1 ms per admitted write, and holds its guarantees through a 30-minute sustained-load soak with 72 crash-restart cycles.
