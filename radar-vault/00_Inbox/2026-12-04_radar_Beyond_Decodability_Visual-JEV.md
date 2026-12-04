---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03252
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Beyond Decodability: Visual-JEV for Auditing Frozen Multimodal Decisions

> Nguồn: https://arxiv.org/abs/2612.03252 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03252v1 Announce Type: cross 
Abstract: Visual-JEV is a framework for transferring external visual representations into frozen decision models and auditing the resulting judgments. A trainable interface maps encoder features into the image slots of an Open-JEV receiver while preserving its backbone, LoRA, and candidate-scoring head. This design accommodates different visual encoders and produces candidate decisions without autoregressive answer decoding. To evaluate transferability, we combine complete-split benchmarks with fixed-weight spatial interventions, validation-controlled probes, and label-changing image pairs. Comparative experiments on multiple visual question-answering benchmarks demonstrate an average relative accuracy improvement of 40.31% across four encoders over their original models' outputs. On the full matched timing benchmark, Visual-JEV achieves an 11.61X speedup in mean end-to-end latency over explicit rationale generation. Controlled experiments further show that preserving spatial correspondence improves visual transfer, while successful decisions also depend on how the frozen receiver uses the transferred evidence. Our study provides an experimental basis for diagnosing transfer failures and evaluating visual interfaces for frozen decision models. Source code is available at https://github.com/staryzj/jev_visual
