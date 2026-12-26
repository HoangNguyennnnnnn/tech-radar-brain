---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.17152
published: "Sat, 26 Dec 2026 00:00:00 -0500"
---

# AeroZoo: A Benchmark of Well-Posed Flow Problems for Foundation Models of Aerodynamics

> Nguồn: https://arxiv.org/abs/2611.17152 · 📅 Sat, 26 Dec 2026 00:00:00 -0500

arXiv:2611.17152v3 Announce Type: replace 
Abstract: Neural surrogates for computational fluid dynamics (CFD) are mostly trained and ranked on datasets that vary one design in one fixed domain. Such datasets cannot test the minimum bar for an aerodynamic foundation model: predicting incompressible flow with the accuracy of CFD, in seconds, for new shapes in new enclosures. They also saturate: on DrivAerML, larger models and longer training barely lower Transolver's error. More training cases still help, but there are only 400. We introduce AeroZoo, a benchmark and training corpus of 3,815 solved flow problems across seven geometry families, eight enclosures, and Reynolds numbers from $10^3$ to $10^8$. Each sample is a well-posed PDE problem, stated as a solver receives it: boundary meshes grouped by type of condition, the values prescribed on them, and the fluid's properties. The targets are time averages of unsteady Reynolds-averaged Navier-Stokes (URANS) solutions with a transition model. The 2,816 samples with a stable time average form the benchmark, with two tasks, an overall flow score $S_{\mathrm{flow}}$ (uniform flow scores 1; lower is better), and 22 frozen splits. On the random split, giving GeoTransolver the boundary conditions lowers its mean velocity error from 89.8% to 15.2% of the inlet speed; predicting uniform flow gives 44.0%. The most accurate model we tested, the boundary-driven transformer ISLA, reaches 6.8% ($S_{\mathrm{flow}} = 0.103$), still about 5 times the change from refining the CFD mesh. On the same test samples, holding out the blobs or the CAD parts barely changes ISLA's error, but holding out the non-box enclosures, or a layout of inlets and outlets, multiplies it by 6.8 to 8.8. The dataset is public; the scoring code will be released.
