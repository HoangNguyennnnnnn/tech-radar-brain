---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02943
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Trajectory Drift Guides Dynamic Inference for Image Restoration

> Nguồn: https://arxiv.org/abs/2612.02943 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02943v1 Announce Type: new 
Abstract: Image restoration is spatially heterogeneous: regions within the same degraded image can differ substantially in content complexity, degradation severity, and recoverable information. However, iterative generative restorers typically apply a shared sampling or decoding schedule to all spatial locations, without adapting regional updates to their evolving restoration states. Existing adaptive approaches often rely on auxiliary learned predictors or architectures explicitly designed for spatially varying computation. We ask whether spatial adaptation can instead be driven directly by intermediate states already produced during inference. To this end, we introduce Trajectory-Drift-Guided Image Restoration (DriftIR), a continuous masked-autoregressive restoration framework with trajectory-guided dynamic inference. At each outer autoregressive round, a conditional diffusion token head generates continuous latent proposals for the currently masked positions and exposes a sequence of predicted-clean estimates during the same sampling pass. We define the temporal variation of these estimates as \emph{trajectory drift} and use it to guide commit--remask decisions: proposals with lower trajectory drift are committed as visible context, whereas the remaining positions stay masked and receive new proposals in subsequent rounds under updated context. This inference-only policy requires neither policy-specific supervision nor a separately trained confidence or routing model. Extensive experiments show that DriftIR achieves competitive restoration quality against strong existing methods and outperforms static DriftIR inference across all reported quality metrics at comparable inference time.
