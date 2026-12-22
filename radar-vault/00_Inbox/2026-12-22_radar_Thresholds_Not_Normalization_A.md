---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29758
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Thresholds, Not Normalization: A Homeostatic Spiking Layer at Parity Without the Overhead

> Nguồn: https://arxiv.org/abs/2612.29758 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29758v1 Announce Type: new 
Abstract: Spiking neural networks processing long event streams frequently rely on normalization to match input currents to a fixed firing threshold. During training, this reliance introduces batch reductions, square roots, and divisions at every timestep; at inference, per-timestep normalization folds into $T$ stored scale-and-shift pairs per neuron, and per-sample normalization cannot be folded at all. We propose adapting the threshold itself instead of the incoming current. We introduce HomeoLayer, a leaky integrate-and-fire layer featuring $\ell_2$-normalized weights, a per-feature affine transform, closed-form spike-probability gradients, and an end-to-end learned threshold controller. Pooling this controller over the batch or layer recovers the classic BatchNorm/LayerNorm dichotomy. At inference, HomeoLayer utilizes only additions and multiplications, stores no running statistics, and remains completely batch-independent. Across two architectures and four datasets (SHD, SSC, GSC, and N-MNIST), HomeoLayer achieves parity with per-timestep batch normalization while maintaining a fraction of the per-neuron state. Furthermore, learning the firing rate target eliminates the need for manual threshold tuning. Transplanting the controller into existing adaptive models (C-SiLIF and RadLIF) successfully replaces native normalization with a marginal accuracy cost. This work is open-sourced at https://github.com/dooseokjeong/snn_homeolayer
