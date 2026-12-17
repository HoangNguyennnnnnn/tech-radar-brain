---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.26157
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# LLM$^{2}$RBTP: Verified Multi-Robot Behavior Tree Planning and Runtime Adaptation

> Nguồn: https://arxiv.org/abs/2612.26157 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.26157v1 Announce Type: new 
Abstract: Heterogeneous robot teams need policies that respect capabilities, dependencies, and resources while adapting to failures. We present LLM$^{2}$RBTP, which uses a large language model (LLM) to author complete synchronized behavior tree (BT) forests. Static validation checks grounding, causality, synchronization, and resources; bounded contract simulation checks executability. Rejections trigger budgeted correction without deterministic repair. Continuations start from measured failure states and pursue contract-defined goals. Atomic commit checks mission, revision, state, and artifact identity under a mission gate; rejection refreshes context within the remaining call budget. We compare six methods on 50 Isaac Sim tasks with ten configurations each and conduct 40 hardware trials covering thermal inspection, intervention, obstructions, and no-anomaly monitoring. Nominal simulation completion is 90.0%, fault-contract success 80.0%, and hardware success 85.0%. Verification, commit, and physical success remain distinct endpoints.
