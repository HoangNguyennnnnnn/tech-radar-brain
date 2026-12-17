---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.26885
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# Climbing the Ladder: Quantile-based Curricula for the Distributional Approximation of LLMs under Rare Constraints

> Nguồn: https://arxiv.org/abs/2612.26885 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.26885v1 Announce Type: new 
Abstract: Constraining a language model's outputs while preserving its original distribution can be cast as approximating an energy-based target model, a problem for which Distributional Policy Gradient (DPG) provides a principled solution: it fine-tunes the model on its own samples, reweighted via importance ratios relative to the target. DPG, however, only learns from policy samples that satisfy the constraint: when the constraint is rarely met, training receives almost no signal and policy updates are scarce, preventing the learned policy from approaching the target distribution. We propose to address this issue through a curriculum strategy. Instead of seeking to approximate the target distribution directly, we use a sequence of intermediate, easier targets interpolating between the base model and the final target, each approximated by DPG initialized with the policy learned at the previous stage. Given a verifier that scores constraint satisfaction on a continuous scale, we derive these intermediate targets adaptively from the current policy's own samples through upper quantiles, in two variants: progressively stricter thresholds on the score (DPG-Step-Threshold), and exponential tilts of the base model with increasing score moments (DPG-Step-Moment). On lexical constraints with base satisfaction rates down to $10^{-6}$, and on personalization constraints defined by a classifier, both variants avoid the collapse and the seed variance of vanilla DPG, and stay closer to the target distribution than a prompting-based approach.
