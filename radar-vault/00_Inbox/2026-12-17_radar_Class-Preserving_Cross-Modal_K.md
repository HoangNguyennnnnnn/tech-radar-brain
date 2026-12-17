---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23525
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Class-Preserving Cross-Modal Knowledge Distillation

> Nguồn: https://arxiv.org/abs/2612.23525 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23525v1 Announce Type: new 
Abstract: Cross-modal knowledge distillation (CMKD) transfers knowledge between models trained on heterogeneous modalities. Recent methods improve heterogeneous knowledge transfer through adaptive response selection and feature alignment. However, they ignore class-level performance discrepancies between modalities: a globally stronger teacher can still be weaker on specific classes. They also overlook class-structure differences when transferring cross-modal knowledge. Consequently, distillation can improve overall accuracy while degrading individual classes. To address these limitations, we propose Class-Preserving Cross-Modal Knowledge Distillation (CP-CMKD). Student-Adaptive Transfer Calibration uses correctness-aware entropy to focus supervision on misclassified and uncertain samples, while native-model anchoring limits destructive class-space drift. This reduces negative transfer from unnecessary or unreliable cross-modal supervision. Cross-Modal Consensus Distillation extracts shared response and prototype relations instead of directly aligning heterogeneous knowledge. This preserves transferable class structure and reduces negative transfer caused by cross-modal incompatibility. Extensive experiments on multiple benchmarks demonstrate that CP-CMKD improves overall accuracy while reducing the number and severity of degraded classes. The code is available at https://github.com/shicaiwei123/AAAI2027-CP-CMKD.
