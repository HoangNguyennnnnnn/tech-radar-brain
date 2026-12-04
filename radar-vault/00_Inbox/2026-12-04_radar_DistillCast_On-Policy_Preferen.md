---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.05292
published: "Fri, 04 Dec 2026 00:00:00 -0500"
---

# DistillCast: On-Policy Preference Optimization via Self-Distillation for Precipitation Nowcasting

> Nguồn: https://arxiv.org/abs/2612.05292 · 📅 Fri, 04 Dec 2026 00:00:00 -0500

arXiv:2612.05292v1 Announce Type: new 
Abstract: Probabilistic precipitation nowcasting mitigates over-smoothing by modeling rainfall distributions, but still struggles to accurately predict the location and intensity of extreme precipitation, which motivates preference optimization to explicitly align forecasts with skill-based objectives. However, existing methods remain closed and off-policy: they cannot move beyond behaviors already present in the pretrained model, and their fixed preference data also become increasingly misaligned as the policy evolves. To overcome these limitations, we propose DistillCast, the first framework to introduce self-distillation into preference optimization for precipitation nowcasting. By deriving teacher feedback jointly from privileged future radar observations and predictions from the evolving student, DistillCast naturally constructs on-policy corrected candidates beyond the student's native candidate space. Considering the multiscale nature of precipitation, we further introduce a progressive variance adaptive diagnostic reward to evaluate these candidates. It progressively shifts the diagnostic focus from global precipitation organization to local rainfall cores throughout denoising and adaptively weights the two diagnostics based on candidate discriminability. Preference optimization then distills the best corrections validated by the diagnostic reward into the student, preserving the learned corrective capabilities at inference without privileged future observations. Experiments on three radar precipitation datasets show that DistillCast consistently improves four probabilistic models and outperforms the corresponding baselines by up to 183% in regional extreme precipitation nowcasting.
