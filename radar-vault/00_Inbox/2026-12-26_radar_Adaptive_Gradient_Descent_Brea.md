---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.38130
published: "2026-12-25T00:00:00.000Z"
signal: hf 9
---

# Adaptive Gradient Descent Breaks the Silver Rate

> Nguồn: https://arxiv.org/abs/2612.38130 · 📅 2026-12-25T00:00:00.000Z

👍 9 (Hugging Face Daily Papers) · code: https://github.com/sizzziy/adaptive-gd-break-silver — Determining the optimal convergence rate of adaptive gradient descent is a fundamental problem in first-order optimization. For smooth convex minimization, the Silver Stepsize Schedule attains the optimal worst-case rate Θ(T^{-s}) among deterministic schedules fixed in advance, where s=log_2(1+2)approx 1.2716. We construct a deterministic adaptive stepsize policy that achieves a last-iterate objective error of O(T^{-51/40}) uniformly over all dimensions and horizons, using one first-order oracle evaluation per iteration. Since 51/40=1.275>s, this establishes a polynomial separation in worst-case oracle complexity between adaptive and predetermined deterministic gradient descent. Our recursive composition framework also yields a randomized schedule that is sampled before optimization begins and attains the same exponent in expectation for every fixed objective. We further improve the dependence on the condition number for strongly convex minimization and quantify the acceleration achievable with a limited number of function-value evaluations.
