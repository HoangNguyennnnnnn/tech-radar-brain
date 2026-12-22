---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32261
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Relative-PPP: Drift-Suppressed Trajectory Estimation Using Error-Compensated Ionosphere-Free Time-Differenced Carrier Phase

> Nguồn: https://arxiv.org/abs/2612.32261 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32261v1 Announce Type: new 
Abstract: This paper proposes Relative-PPP, a real-time trajectory estimation method using time-differenced carrier phase (TDCP) measurements from a single global navigation satellite system (GNSS) receiver. Precise point positioning (PPP) requires a long convergence period for centimeter-level absolute positioning, whereas TDCP provides precise relative displacements without initial convergence. However, accumulating TDCP-derived displacements leads to drift over time, while cycle slips can significantly degrade trajectory estimation accuracy. Relative-PPP compensates for ionospheric and tropospheric delays and satellite orbit and clock errors using error-compensated ionosphere-free TDCP (EC-IF-TDCP), enabling accurate long-interval constraints in factor graph optimization to suppress drift. Furthermore, a two-dimensional factor combining EC-IF-TDCP and geometry-free TDCP enables frequency-specific cumulative cycle slip estimation without discarding affected observations. Evaluation using five publicly available unmanned aerial vehicle (UAV) flight datasets lasting approximately 20--30 min each demonstrates maximum 3D relative position errors below 0.18 m.
