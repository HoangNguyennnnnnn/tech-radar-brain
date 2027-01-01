---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.50330
published: "Fri, 01 Jan 2027 00:00:00 -0500"
---

# LensGuard: A Python tool for testing automated image evaluators against human judgements

> Nguồn: https://arxiv.org/abs/2612.50330 · 📅 Fri, 01 Jan 2027 00:00:00 -0500

arXiv:2612.50330v1 Announce Type: new 
Abstract: Automated evaluators, from image metrics to LLM judges, score generated and processed images in place of human reviewers, yet their agreement with human judgement varies across tasks. In some studies, researchers use human verdicts to set score thresholds manually, and repeat this work for each study. We developed LensGuard, an open-source, local-first Python tool for testing automated evaluators on images from the task of interest. LensGuard collects blind human accept/reject verdicts or imports existing ones, then fits a threshold for each evaluator on calibration images. It tests each threshold once on held-out images and reports Youden's $J$, a measure of agreement beyond chance, with a 95% confidence interval. The software enforces the order of these steps within each project. Three case studies with held-out sets of 24 to 54 images illustrate this workflow. For the image metric LPIPS, agreement exceeded chance for image quality but could not be distinguished from chance for instruction-guided editing. Researchers can thus choose evaluators based on measured agreement with human verdicts.
