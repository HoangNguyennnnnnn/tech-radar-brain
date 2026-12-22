---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29951
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Speckle, Looks, and Coherent Nuisance: The Sample Complexity of Learning from Coherent Wireless Measurements

> Nguồn: https://arxiv.org/abs/2612.29951 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29951v1 Announce Type: new 
Abstract: Millimeter-wave radar senses human pose through information that is heterogeneous across body parts, intermittent across frames, and erased by the pose itself through occlusion. An estimator trained on such data borrows the parts that it cannot measure from the training prior, and when the population changes while the sensor does not, the change reaches these parts through two channels: the shrinkage bias of the visible parts, propagated through the conditional prior, and a change of the conditional prior itself. For Gaussian priors, the propagated bias is unavoidable in the minimax sense without target data, and its minimax regret is the product of a propagation factor of order ({\sigma}2)\b{eta}J , where \b{eta}J < 2 is the lower-tail exponent of the information and {\sigma}2 the noise level, and an estimation factor of order 1/N in the number of unlabelled target observations; halving it costs either twice the target data or 3.01/\b{eta}J dB of signal-to-noise ratio. Under self-masking erasure, a further component, the price of self-masking, depends on neither. The same information profile sets the Bayes risk, which decays as {\sigma}2 min(\b{eta},mT,1) in terms of the lower tails of the pose-dependent gain and of the scintillation over T looks. Exact Bayes computations on real poses reproduce these rates, and on two public mmWave datasets trained networks apply the source conditional prior to their own visible estimates, with an excess risk that grows with the noise level at a rate comparable to that of the risk.
