---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2506.22255
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Projected Compression: Trainable Projection for Efficient Transformer Compression

> Nguồn: https://arxiv.org/abs/2506.22255 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2506.22255v2 Announce Type: replace 
Abstract: While recent large language models achieve impressive performance, their computational cost remains prohibitive. Moreover, model sizes are expected to continue growing, as suggested by scaling laws, further motivating interest in effective compression techniques. In this work, we introduce Projected Compression (PC), a model compression technique that reduces model weights by utilizing projection modules. PC parameterizes each compressed weight as a trainable projection of the frozen base weight matrix plus a trainable direct term. This parameterization preserves access to the full pretrained weights during recovery while ultimately producing an ordinary smaller dense model. We show that PC retains the same reachable compressed weight space as direct recovery but induces a different, pretrained-weight-dependent optimization geometry. Experiments across model sizes and compression ratios show that PC improves over baselines primarily at high compression rates (70-90%), while analysis of the learned projections reveals increasing contributions from channels excluded by the initial pruning decision, and a control that zeroes the discarded pretrained weights removes nearly all of PC's advantage at 90% compression.
