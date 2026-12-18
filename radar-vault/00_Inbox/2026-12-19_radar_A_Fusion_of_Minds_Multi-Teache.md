---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28238
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# A Fusion of Minds: Multi-Teacher On-Policy Distillation across Dynamic Depth

> Nguồn: https://arxiv.org/abs/2612.28238 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28238v1 Announce Type: new 
Abstract: Multi-teacher on-policy distillation (MOPD) consolidates reinforcement learning (RL) specialists into a single student, yet mainstream methods supervise only the final output, overlooking how predictions take shape across depth. We find that RL specialists diverge most from their shared base model at intermediate layers, where large teacher-student gaps persist under output-only distillation. We propose Depth-MOPD to realize a fusion of minds across depth: along student trajectories, it fuses specialists' intermediate predictions weighted by alignment with the student's needs and uses the resulting losses to dynamically select high-loss layers online. Across two model families and three scales in mathematics, coding, and instruction following, Depth-MOPD closes roughly 90% of the base-to-specialist gap, outperforms all output-only baselines (8.2-14.5 percentage points higher overall recovery than domain-routed MOPD), and surpasses the coding specialist on average at every scale. Dynamic layer selection further outperforms full-depth supervision with 39.7% less training compute. Analysis shows that intermediate layers sustain broader specialist fusion than final outputs, shifting from balanced early mixtures to domain-specific deeper ones.
