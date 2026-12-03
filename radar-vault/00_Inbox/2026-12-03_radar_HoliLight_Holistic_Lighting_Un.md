---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02776
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# HoliLight: Holistic Lighting Understanding, Estimation, and Editing

> Nguồn: https://arxiv.org/abs/2612.02776 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02776v1 Announce Type: new 
Abstract: We present a holistic framework for light understanding, environment-map estimation, and image relighting. Traditionally, these three problems have been addressed separately: light understanding models predict properties of the individual sources of light within that image (e.g., the sun, lamps, ceiling lights). Environment-map estimation models generate a high-dynamic-range (HDR) image of the scene surrounding an input image. And image relighting models simulate how the scene would appear under altered light sources (e.g., a turned-off table lamp). In this work, we argue that the solutions to these problems can complement each other: a good light understanding prior improves environment-map estimation; a good environment-map estimation model improves image relighting; and relighting requires a human-editable lighting representation, provided by a light understanding model. Our key insight is that by treating regular photos as the center-crops of 360{\deg} equirectangular panoramas, we are able to process both images and panoramas in a unified way. We demonstrate that our holistic light understanding, panorama estimation, and editing framework outperforms specialized state-of-the-art methods in light-estimation accuracy and relighting tasks. Additionally, our formulation enables entirely novel capabilities, such as editing off-screen light sources in images or editing environment maps in their native representation.
