---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03785
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Teacher Forcing Variants as Implicit Regularizers: A Perturbation Analysis with Application to Opportunistic Teacher Forcing

> Nguồn: https://arxiv.org/abs/2612.03785 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03785v1 Announce Type: new 
Abstract: Recurrent neural networks (RNNs) for sequence modeling and dynamical system reconstruction are most commonly trained with teacher forcing (TF), which is easy to optimize but suffers from exposure bias: at inference time the model must run autonomously on its own predictions, a regime it never experienced during training. Many methods mix teacher-forced and autonomous training, including input-noise training, scheduled sampling, interpolation between ground truth and prediction, generalized teacher forcing, and sparse teacher forcing. What these methods implicitly optimize has not been compared in a common form. We present a perturbation analysis around the teacher-forced trajectory, linearized to first order in the propagated errors with the squared loss kept exact, showing that, under explicit assumptions, these variants can all be read as the pure TF loss plus a data-dependent quadratic regularizer that penalizes local prediction errors propagated through products of Jacobians, with a method-specific weighting. We apply this view to our previously proposed opportunistic teacher forcing (OTF), which runs the model autonomously where observations are missing. In OTF the regularizer acts at full strength inside observation gaps, with weights fixed by the observation pattern, so the only tunable part comes from the forcing variant used within observed intervals. Because the gap mask is deterministic, we bound the gap penalty in terms of the gap length. We further discuss how the balance between the TF loss and the regularizer, set implicitly by each method's weighting, offers a lens on overfitting and training failure, with the cross term between base error and autonomous drift as a possible additional effect, and we note an analogy with the Network Information Criterion. The analysis is theoretical; numerical validation is left to forthcoming work.
