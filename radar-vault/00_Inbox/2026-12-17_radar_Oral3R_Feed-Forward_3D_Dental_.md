---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23706
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Oral3R: Feed-Forward 3D Dental Surface Reconstruction From Five Intra-Oral Photos

> Nguồn: https://arxiv.org/abs/2612.23706 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23706v1 Announce Type: new 
Abstract: Routine five-view intra-oral photographs document dental anatomy during orthodontic treatment but lack 3D surface geometry for assessing spatial relationships and morphological changes. Recovering 3D surfaces of both dental arches and adjacent gingiva remains challenging due to sparse and uncalibrated views, weak enamel texture, and specular reflections. Existing methods either rely on predefined shape statistics that may constrain patient-specific geometric detail, or generative priors that would introduce anatomically unfaithful geometry. We present Oral3R, the first feed-forward framework for joint reconstruction of both dental arches and adjacent gingiva from five intra-oral photographs without camera parameters or test-time geometric optimization. To recover both coherent arch geometry and fine crown morphology, its hierarchical architecture combines multi-view point-map global prediction with local occlusal enhancement. We train our model on both synthetic renderings from intra-oral scans (IOS) and real clinical photographs paired with IOS. Progressive dual-domain geometry learning sequentially trains the global prediction and local enhancement networks, advancing each from pixel-aligned synthetic supervision to mixed-domain adaptation. On real data, Oral3R achieves Chamfer distances of 0.350 mm for tooth surfaces and 0.618 mm for complete dental surfaces, outperforming competing methods.
