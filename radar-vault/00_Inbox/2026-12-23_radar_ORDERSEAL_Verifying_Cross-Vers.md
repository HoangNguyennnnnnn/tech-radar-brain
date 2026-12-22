---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31468
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# ORDERSEAL: Verifying Cross-Version Reduction-Order Equivalence in Collective Communication Libraries

> Nguồn: https://arxiv.org/abs/2612.31468 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31468v1 Announce Type: new 
Abstract: LLM training routinely upgrades collective libraries like NCCL for new features, yet silent changes in reduction seman- tics break bitwise alignment during resumed training or post- training. Existing methods either re-run expensive training unsoundly, demand invasive kernel rewrites for reproducible summation, or model chunk transfers without exact reduction trees and compiler semantics. We observe that cross-build divergence is topology- sensitive yet finalized inside the native host planner before launch, while production schedules repeat periodically across large tensors. Based on this observation, we design OR- DERSEAL, a verification system that checks cross-version reduction-order equivalence in unmodified NCCL builds with- out re-training. ORDERSEAL seals build-time compiler se- mantics, replays metadata-only traces through the native host planner before launch via shadow-state bisimulation, and proves equivalence offline on a periodic Reduction IR. On 16 Hopper GPUs across two NCCL releases, ORDERSEAL isolates spread-placement divergence with bit-exact GPU witnesses, adds 0.73% capture overhead, and replays 2.36x faster with 79.1% less memory.
