---
type: rss-capture
created: 2026-10-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2610.09195
published: "Thu, 08 Oct 2026 00:00:00 -0400"
---

# StableGrasp: Reconstructing Physically Stable Human Hand Grasps from Single Images

> Nguồn: https://arxiv.org/abs/2610.09195 · 📅 Thu, 08 Oct 2026 00:00:00 -0400

arXiv:2610.09195v1 Announce Type: new 
Abstract: Reconstructing a physically stable human grasp from a single RGB image is challenging because physically modeling grasps is itself difficult, and the problem requires estimating not only a visually constrained hand pose but also a control target that stabilizes the grasp. Existing methods either model only visual hand geometry without considering physics, or rely on less plausible physical modeling, which limits the physical validity of the resulting grasps. In this paper, we present StableGrasp, a differentiable simulation-based optimization framework that explicitly separates the visual hand pose from the control target that determines the grasping forces. Our method jointly optimizes hand geometry and control by minimizing the kinetic energy of the grasp in a differentiable simulator, while regularizing the hand geometry to preserve visual consistency and geometric plausibility. The reconstructed grasps are substantially more stable under rigorous physical simulation, while remaining visually consistent with the input images and geometrically plausible. Experiments show that our approach produces far more stable grasps than alternative hand-control strategies, benefiting visual-only grasp reconstruction pipelines by turning their outputs into physically stable grasps.
