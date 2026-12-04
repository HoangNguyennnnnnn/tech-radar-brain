---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03711
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# How Far Should Unlearning Go? Reference-Calibrated LLM Unlearning with Retain-Only Proxies

> Nguồn: https://arxiv.org/abs/2612.03711 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03711v1 Announce Type: new 
Abstract: Large language model unlearning aims to remove the influence of specific training data while preserving model utility, yet continued optimization can drive target preferences below the retain-only model's level, causing distributional overshoot. We propose Reference-Calibrated Unlearning, decoupling target-behavior estimation from training regulation. Specifically, LoRA Reference Construction (LRC) fine-tunes the base model on the retain set via LoRA to build a low-cost retain-only proxy reference model; Reference-Guided Early Stopping (RGES) selects checkpoints and stops training based on behavioral gaps between unlearning checkpoints and the reference model, while Reference-Guided Distillation (RGD) supervises updates directly with the reference model's output distributions. Preliminary experiments on TOFU and MUSE support our framework for reference construction and unlearning calibration.
