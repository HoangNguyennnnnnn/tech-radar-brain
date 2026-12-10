---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.13879
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# DeFormer: Deformation Transformers with Contact-Aware Local Corrections for Full-Vehicle Crash Simulation

> Nguồn: https://arxiv.org/abs/2612.13879 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.13879v1 Announce Type: new 
Abstract: Crashworthiness analysis relies on repeated finite-element impact simulations to evaluate how vehicle designs protect occupants, making fast AI surrogates valuable for design exploration. We study time-conditional prediction, which maps an undeformed mesh, its nodal features, and a query time directly to a deformed shape. Although GeoTransolver achieves state-of-the-art accuracy on industrial crash benchmarks, its time-conditional predictions exhibit local surface noise, temporally inconsistent motion, and shells passing through one another. DeFormer addresses these gaps with a predictor that wraps GeoTransolver's unchanged global stage in neighborhood attention, followed by an optional corrector operating on contacts detected on the predicted shape. Under a shared evaluation protocol on the fixed-mesh thickness dataset PX Yaris, the predictor lowers test position error relative to GeoTransolver by 20%. The predictor accounts for most of the accuracy gain, whereas a matched-corrector control shows that contact edges chiefly suppress spurious shell crossings.
