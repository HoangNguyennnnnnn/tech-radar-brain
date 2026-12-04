---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03112
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# ES-Suite: A Multi-Task Benchmark and Measurement Study of Environment-Sensor Shifts

> Nguồn: https://arxiv.org/abs/2612.03112 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03112v1 Announce Type: new 
Abstract: Evaluating sensing choices across perception tasks requires alternative captures of the same scene, aligned annotations, and acquisition-cost measurements. We present ES-Suite, a multi-task benchmark and measurement study of environment-sensor shifts. ImageNet-ES Meta aligns annotations for detection, instance segmentation, referring expression comprehension and segmentation, and captioning with controlled recaptures. Task-specific human review and annotation audits support approximately 2.2 million annotation-capture associations. Real-ES Meta adds 15,950 captures of 36 physical scenes with acquisition records. Together, they enable matched comparisons across tasks and models. Across 66 models and six tasks on ImageNet-ES Meta, we characterize sensing headroom, near-optimal settings, selection signals, and shared-camera trade-offs. Auto-exposure leaves substantial headroom, but prediction reliability need not imply capture-selection utility: under the evaluated protocols, confidence better distinguishes successful localization and grounding predictions, yet pixel entropy matches or exceeds its mean capture-selection performance. Sensing choices transfer imperfectly across models, and single-task selectors leave gaps to a ground-truth-assisted joint-task reference. Physical-scene experiments reproduce task/model-dependent preferences under the tested conditions, while live Jetson-camera measurements quantify acquisition, inference, and energy costs under bounded capture budgets.
