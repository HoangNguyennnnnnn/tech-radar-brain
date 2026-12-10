---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14220
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# TIPBO: TabPFN-Informed Priors for High-Dimensional Bayesian Optimization

> Nguồn: https://arxiv.org/abs/2612.14220 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14220v1 Announce Type: new 
Abstract: Bayesian optimization has long struggled with the curse of dimensionality: in high-dimensional spaces, limited evaluations weakly constrain surrogate models and make performance depend heavily on structural assumptions. Recent high-dimensional BO (HDBO) methods introduce such structure through embeddings, subspaces, learned surrogates, and other restrictions, often reporting gains over standard Gaussian-process BO (GPBO). We show that these comparisons can be confounded by benchmark geometry: many analytic benchmarks commonly used in HDBO place the optimum at the origin or have optima with identical coordinate values, favoring optimizers whose candidate-generation geometry aligns with these structures. We therefore re-evaluate representative HDBO methods under a meta-tuned, 10-seed protocol on 50 shifted-weighted analytic tasks and 20 real-world high-dimensional tasks. This reassessment shows that standard GPBO can remain highly competitive: BO with dimension-scaled priors (BO-DSP), which simply scales its automatic relevance determination (ARD) lengthscale prior with ambient dimension, often matches or outperforms specialized HDBO methods. Motivated by these findings, we propose TabPFN-Informed Priors for Bayesian Optimization (TIPBO), which uses a Tabular Prior-Data Fitted Network (TabPFN) to strengthen rather than replace the GP surrogate. TIPBO converts TabPFN predictive means and input gradients into a prior-mean signal and an ARD lengthscale prior for a residual GP, preserving GP posterior uncertainty for acquisition. Against six representative baseline methods, TIPBO achieves a mean rank of 1.49 in regret-AUC across 70 benchmark tasks and ranks in the top two on 65 of 70 tasks.
