---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03195
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Target-Entropy Direct Preference Optimization

> Nguồn: https://arxiv.org/abs/2612.03195 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03195v1 Announce Type: new 
Abstract: Direct preference optimization (DPO) has become a widely used approach for aligning language models with pairwise preferences. However, its relative ranking objective does not explicitly control the predictive confidence of the policy on preferred responses, allowing preference optimization to produce overly sharp token distributions. Although entropy maximization can alleviate overconfidence, unconstrained entropy promotion may introduce excessive uncertainty. We propose Target-Entropy DPO, a simple extension that steers the average token-level predictive entropy of preferred responses toward a prescribed target. The resulting two-sided regularization preserves the original DPO objective while discouraging both entropy contraction and uncontrolled entropy growth. Target-Entropy DPO requires no additional reward model or data annotation and introduces minimal implementation overhead. Across full-parameter preference-tuning experiments with multiple random seeds and judge models, our method consistently improves alignment performance, outperforming DPO and several recently proposed variants on both Mistral-7B and Llama-3-8B. Further analysis demonstrates that moderate target entropy provides a better quality-confidence trade-off than one-sided entropy regularization. All code and materials will be open-sourced.
