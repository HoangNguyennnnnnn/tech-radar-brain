---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19715
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# EASE: Guiding Vision-Language-Action Model Quantization with Execution-Aware Sensitivity

> Nguồn: https://arxiv.org/abs/2612.19715 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19715v1 Announce Type: new 
Abstract: Post-training quantization (PTQ) offers a practical way to reduce the deployment cost of vision-language-action (VLA) models. When uniform low precision cannot preserve control fidelity, mixed-precision PTQ relies on sensitivity estimation to identify which layers should retain higher precision. Existing sensitivity criteria mainly measure internal numerical distortion or action-level deviation, overlooking how quantization perturbations propagate through robot execution and affect downstream task performance. Consequently, these criteria can yield precision allocations that substantially degrade performance, particularly when applied to the sensitive action generators. We identify the need for an intermediate perspective between action deviations and task outcomes that captures robot-dependent execution information. To this end, we propose Execution-Aware Sensitivity Estimation (EASE), guiding mixed-precision quantization of VLA action generators. EASE models how quantization-altered action commands translate into horizon-wide motion discrepancy and evaluates its execution significance under the robot's current configuration. Together, these components provide an execution-aware sensitivity signal for layer prioritization. Experiments across simulation benchmarks show that EASE improves average task success by \textbf{0.44}--\textbf{8.06} percentage points over the strongest evaluated external baseline. Real-robot experiments further demonstrate its effectiveness.
