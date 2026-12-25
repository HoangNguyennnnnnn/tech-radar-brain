---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.38055
published: "Thu, 24 Dec 2026 00:00:00 -0500"
---

# 4D Radar Scan-to-Scan Registration using Doppler Translation Fusion

> Nguồn: https://arxiv.org/abs/2612.38055 · 📅 Thu, 24 Dec 2026 00:00:00 -0500

arXiv:2612.38055v1 Announce Type: new 
Abstract: 4D imaging radar works in adverse conditions, but its sparse, noisy scans are hard to register, and geometric pipelines ignore two radar-native cues, Doppler velocity and radar cross section (RCS). We present Doppler-RCS Gated Registration (DRG) for consecutive 4D radar scans. DRG estimates each scan's ego-velocity from Doppler and gives every point a weight that measures its consistency with ego-velocity. Each point then gets a 37-dimensional descriptor that combines the geometric Fast Point Feature Histogram (FPFH) with four radar channels. Correspondences are the mutual nearest neighbours in this descriptor space. A Doppler-RCS gate keeps a correspondence only if its source point and its target point agree in RCS and in ego-compensated Doppler residual. RANSAC with Cauchy refinement, each correspondence scaled by the weights of its source and target points, gives the rotation and a geometric translation. This translation is fused with the Doppler-derived translation by inverse-variance weighting. Against state-of-the-art geometric and learned methods, DRG lowers translation error on most sequences at comparable rotation accuracy, mainly through this fusion. The code will be released as open source for the community: https://github.com/minhduc251101/DRG.git.
