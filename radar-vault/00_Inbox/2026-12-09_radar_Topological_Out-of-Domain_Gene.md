---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2606.22969
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Topological Out-of-Domain Generalization in Dynamical Systems Reconstruction

> Nguồn: https://arxiv.org/abs/2606.22969 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2606.22969v2 Announce Type: replace 
Abstract: Predicting the behavior of dynamical systems (DS) beyond the dynamical and parameter regimes observed in training is a pivotal and essentially unresolved problem in scientific ML. It is central to any good scientific theory, which we expect to be able to make predictions about regimes not covered by currently available data. Recent hierarchical and hyper-network guided approaches for DS reconstruction (DSR) enable training on many DS simultaneously, and revealed that extracted latent features are often related to crucial control parameters of the underlying DS that varied across the training corpus. However, true out-of-domain forecasting abilities of these models, e.g., across tipping points, remain limited, and fine-tuning, or even full model retraining, on time series from the new dynamical regime is usually required. Here, we mathematically analyze the root of these limitations in previous model formulations and identify three core shortcomings rooted in a mismatch between structural assumptions of the reconstruction model and typical properties of physical systems. We propose a combination of remedies for these shortcomings, most importantly feature splitting, and furthermore derive a bound on the extrapolation error. We demonstrate empirically that our techniques allow for accurate zero-shot prediction into new dynamical regimes outside the observed training regime, as, e.g., encountered across tipping points.
