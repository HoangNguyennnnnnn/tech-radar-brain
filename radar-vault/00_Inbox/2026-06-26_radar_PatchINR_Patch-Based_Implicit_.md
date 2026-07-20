---
type: rss-capture
created: 2026-06-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2606.25534
published: "Thu, 25 Jun 2026 00:00:00 -0400"
---

# PatchINR: Patch-Based Implicit Neural Representations for Efficient and Scalable Inference

> Nguồn: https://arxiv.org/abs/2606.25534 · 📅 Thu, 25 Jun 2026 00:00:00 -0400

arXiv:2606.25534v1 Announce Type: new 
Abstract: Implicit Neural Representation (INR) provides an effective approach for continuous signal modeling, but classical per-pixel inference results in quadratic growth in inference count, leading to dramatically increased computational costs in high-resolution application scenarios. To address this issue, we propose a patch-based approach that treats non-overlapping patches as fundamental processing units and predicts entire pixel patches in a single forward pass, significantly reducing the number of inference queries required. To validate the effectiveness of our approach, we propose a hardware acceleration architecture on the Field Programmable Gate Array (FPGA) platform for the INR model, which features a configurable pipeline and supports dual-precision computation. Our patch-based INR achieves comparable reconstruction quality to pixel-level INR (34.97 dB PSNR with 2 x 2 patches) while reducing inference latency by 75% with only 0.6% parameter overhead.
