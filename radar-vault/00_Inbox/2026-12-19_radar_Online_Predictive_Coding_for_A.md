---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27250
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Online Predictive Coding for Adaptive Shape Control of Soft Robots

> Nguồn: https://arxiv.org/abs/2612.27250 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27250v1 Announce Type: new 
Abstract: Soft robots are well suited to tasks requiring adaptability and safe interaction, but their compliance introduces nonlinear effects that make modeling difficult. Therefore, they are typically controlled with data-driven methods trained offline on fixed data. Prior work has proposed online learning mechanisms to improve controllers without retraining the policy. Inspired by theories of adaptive behavior in biological systems, where prediction-error minimization can be cast as a free-energy-minimizing process, we propose the Predictive Coding Recurrent Neural Network with known Inputs (PC-RNN-I), a bio-inspired online learner that refines its predictions through repeated inference steps and precision learning. We demonstrate it on shape control with a cable-driven soft arm, showing that naively closing the loop around a learned recurrent policy degrades tracking below the open-loop policy itself, a failure not observed for the feedforward policies previously corrected this way, whereas an adaptive reference correction driven by online learners recovers and improves it without an additional offline training dataset. Furthermore, we benchmark recurrent and non-parametric online learners as adaptive forward models in open-and closed-loop tasks, including temporary faults. Our method achieves the lowest tracking error, thanks to its low prediction error and variance.
