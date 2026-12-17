---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23714
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# EA-IID: Exposure-Aware Intrinsic Image Decomposition for Exposure Correction

> Nguồn: https://arxiv.org/abs/2612.23714 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23714v1 Announce Type: new 
Abstract: Exposure correction aims to recover well-exposed images from under- or over-exposed inputs. Most existing methods directly learn an RGB-to-RGB mapping without explicitly separating exposure-invariant scene properties from exposure-dependent appearance. We revisit exposure correction from the perspective of intrinsic image decomposition and propose Exposure-Aware Intrinsic Image Decomposition (EA-IID), which explicitly separates exposure-invariant albedo from exposure-dependent shading. EA-IID enforces consistent albedo across different exposures of the same scene and calibrates the corresponding shading to reconstruct a canonical exposure. Since ground-truth albedo is unavailable for real scenes, we use pseudo-albedo estimates from a pretrained intrinsic decomposition model with uncertainty-aware supervision, together with cross-exposure consistency regularization. Experiments on intrinsic decomposition and exposure-correction benchmarks show that EA-IID produces more consistent albedo across exposure levels while achieving state-of-the-art exposure-correction performance. The project page is available at https://hyunjun-koh.github.io/EA-IID/.
