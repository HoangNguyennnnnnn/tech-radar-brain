---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17788
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Recovering Variable-Level Sensitivities in Controlled Koopman Models

> Nguồn: https://arxiv.org/abs/2612.17788 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17788v1 Announce Type: new 
Abstract: Data-driven Koopman models of controlled dynamical systems are usually evaluated by forecasting accuracy. Process monitoring raises a structural question as well: which measured variables and which actuators influence a given output, with what signs, and with what delays. We construct a bilinear Koopman predictor that provides a closed-form answer to this question. Each measured variable, at each time lag, is lifted through its own block of random features, and every later stage is linear, so the sensitivity of an output to any past variable, its direct sensitivity to any actuator, and the mixed term through which an actuator reshapes the state sensitivity are explicit functions of the trained weights. These readouts need no backpropagation or finite differencing, do not depend on the latent coordinates, and are stable across redraws of the features. Treated as estimation targets, they are not equally recoverable: we prove that a variable's deletion cost is estimable at the prediction rate, that the structured-ridge sup-norm bound for its signed sensitivity has a strictly smaller rate exponent than the $L^2$ prediction bound, and that on block-additive H\"older classes no estimator recovers the derivative at the prediction rate. Empirically, in ten repeated runs of the structured-ridge estimator on a designed system, deletion-cost error decays faster than sensitivity error in every run, and on a reactor with analytic Jacobians and on the Tennessee Eastman process, the trained model's closed-form actuator sensitivities have lower error than those of an EDMDc baseline in every repeated run.
