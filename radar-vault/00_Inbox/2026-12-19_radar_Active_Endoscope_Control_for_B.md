---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28394
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Active Endoscope Control for Bimanual Handover:Action Feasibility and Lower Bounds on Motion

> Nguồn: https://arxiv.org/abs/2612.28394 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28394v1 Announce Type: new 
Abstract: In bimanual handover, a robot may have to move the endoscope before it can tell whether the current view suffices for gripper closure. Using jaw and object geometry, we test for a common gripper correction across all states consistent with the images. Two states can yield identical observation histories at a fixed view yet require incompatible corrections. To complete every handover, a causal policy must move in all cases still indistinguishable from such a pair at the last opportunity to change views. Summing their shortest admissible moves gives a lower bound on total angular travel. Closed-loop simulations covered four handover tasks involving rings, straight needles, sphere clusters, and curved needles. In one curved-needle layout, each of nine fixed views left a conflicting pair among 18 constructed handovers. To avoid an infeasible command, any fixed-view policy must withhold correction in both cases, leaving at most 16 successes. Our policy completed all 18 with at most one move per handover. With a 410-ms correction deadline, it attained the 2.70{\deg} bound. Extending the deadline to 440 ms let the controller wait for the first image. From the same starting view, the bound fell to 0.30{\deg}, and our policy traveled 0.662{\deg}.
