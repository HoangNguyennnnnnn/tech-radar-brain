---
type: rss-capture
created: 2026-11-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.33392
published: "Thu, 26 Nov 2026 00:00:00 -0500"
---

# BreathSplat: Grounding One Smooth Motion in the Breathing Phase for 4D Cone-Beam CT

> Nguồn: https://arxiv.org/abs/2611.33392 · 📅 Thu, 26 Nov 2026 00:00:00 -0500

arXiv:2611.33392v1 Announce Type: new 
Abstract: Four-dimensional cone-beam computed tomography (4D-CBCT) images the anatomy of a breathing patient, but sees each breathing phase from only a few angles. Breathing, however, is a smooth motion that repeats; it has a phase. Existing methods exploit this either by reconstructing the anatomy as a function of the breathing phase, often through bins, or by estimating smooth dynamic motions in time. Yet none of these grounds one smooth motion in the phase. We thus propose to share projections across breathing phases with splines. Specifically, we represent the 4D volume with dynamic Gaussians whose motion uses B-splines in space and time. We ground the motion state in the respiratory phase, which we read from well-studied conventional surrogates. Projections at the same phase in different breathing cycles then constrain the same anatomy and motion. On simulated lung scans, our method, BreathSplat, outperforms recent dynamic methods in reconstruction and motion accuracy, including those given the ground-truth phase. We further show qualitatively, on two real patient scans, that our method provides clearer reconstructions than the state of the art.
