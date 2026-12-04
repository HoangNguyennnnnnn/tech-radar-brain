---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03142
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Beyond Image Stitching: A Novel Formulation of Image Stitching Based on Geometric and Photometric Consistency

> Nguồn: https://arxiv.org/abs/2612.03142 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03142v1 Announce Type: new 
Abstract: Image stitching acquires a wide field-of-view image from an image pair, and deep learning has broadened its applicability to highly underconstrained scenarios. However, large parallax and exposure differences degrade geometric and photometric fidelity, and a validation metric for such fidelity is lacking. We therefore introduce a novel formulation, Field-of-View Expansion (FoVE). FoVE requires explicit visibility estimation and photometric consistency between inputs, so geometrically and photometrically faithful predictions can be obtained and evaluated. To meet these requirements, we propose SimFoVEDS, a synthetic dataset of input/output pairs with photometric consistency and geometrically valid region masks. We also propose FoVE-Former, an architecture that exploits these pairs for pixel-wise warping and efficient blending under highly underconstrained conditions. Experiments on a challenging benchmark demonstrate the effectiveness of the proposed dataset and model. Strong zero-shot performance on in-the-wild images highlights the practicality of FoVE. The dataset and code are available at https://toyotafrc.github.io/FoVE-Proj/.
