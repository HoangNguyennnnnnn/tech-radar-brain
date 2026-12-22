---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32184
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Same Objective, Different Moments: Residual-Guided Temporal Resampling for VLA Continuation

> Nguồn: https://arxiv.org/abs/2612.32184 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32184v1 Announce Type: new 
Abstract: Continued adaptation of task-adapted vision-language-action (VLA) policies aims to improve performance under limited training budgets. Temporal resampling reallocates training effort across trajectory moments, but uncorrected non-uniform sampling also shifts the baseline continuation objective, with uncertain effects on adaptation. We introduce Residual-Guided Temporal Resampling (ReTime), which uses Flow-Matching residuals from a frozen starting policy to prioritize high-error moments while applying importance correction to preserve the baseline continuation objective and its expected raw gradient. Across six simulation and real-world settings with Florence and Qwen backbones, ReTime achieves the highest average performance among the evaluated methods. On SimplerEnv with the Florence backbone, 500 additional updates improve success by 24.91 percentage points over the starting policy and 12.76 points over the strongest continuation baseline. In a separate ablation, adding importance correction under the same temporal proposal increases strict success by 4.69 percentage points. During extended training on the phone packing task with Florence, ReTime continues to improve after Uniform begins to decline. At epoch 60, ReTime reaches 86.7% task progress, 30.0 percentage points above Uniform. These findings highlight the complementary benefits of targeted temporal allocation and importance correction for efficient continued VLA adaptation.
