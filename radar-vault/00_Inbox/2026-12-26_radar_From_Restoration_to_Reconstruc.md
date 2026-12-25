---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2509.17789
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# From Restoration to Reconstruction: Rethinking 3D Gaussian Splatting for Underwater Scenes

> Nguồn: https://arxiv.org/abs/2509.17789 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2509.17789v2 Announce Type: replace 
Abstract: Underwater 3D reconstruction must contend with wavelength-selective absorption, scattering veil, and sweeping caustics that obscure distant structures, distort color, and bake mid-water floaters into radiance fields. Single-medium physical 3D models remain ill-posed without restoration priors, whereas cascading 2D underwater image restoration (UIR) models either corrupts 3D geometry through cross-view inconsistencies and single-model bias or forfeits real-time rendering. We present Restoration Splatting (R-Splatting), which turns cross-model disparities among multiple 2D restorers from conflicting targets into complementary medium observations of one raw-anchored 3D Gaussian scene. To harvest multi-UIR priors without pretrained 2D backbones or per-frame neural latency, a View-Shared Neural Field (VSNF) factors intrinsic spherical-harmonic color adaptation and 3D Beer-Lambert transport onto a view-invariant appearance space, caching modulated parameters once per medium state for real-time rendering across raw, restored, and reference-guided water conditions. In parallel, Per-Gaussian Stochastic Opacity (PGSO) calibrates 3D primitive reliability from cross-view opacity-gradient sign conflict alongside ray depth-variance regularization, eliminating floaters without global opacity resets that erode fine coral geometry. Evaluated with our physics-calibrated Track-Referenced Assessment of Contrast (TRAC) across SeaThru-NeRF and our six-scene $360^\circ$ BlueCoral3D benchmark, R-Splatting achieves top overall surface contrast, lowest submerged-chart neutral color error at $\Delta E_{00}=10.33$, a 35% sparse depth error reduction over 3DGS on BlueCoral3D from 0.045 to 0.029, and 218 FPS cached rendering. Code and data are available at https://github.com/edhuang1/R-Splatting.
