---
type: rss-capture
created: 2026-12-05
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.05538
published: "Fri, 04 Dec 2026 00:00:00 -0500"
---

# Implementation Variability Makes Sepsis-3 an Inconsistent Measuring Model for Early AI Prediction on Clinical Data

> Nguồn: https://arxiv.org/abs/2612.05538 · 📅 Fri, 04 Dec 2026 00:00:00 -0500

arXiv:2612.05538v1 Announce Type: new 
Abstract: Electronic health records (EHRs) have enabled AI-assisted early disease prediction. Most approaches apply consensus definitions to future clinical values and train models to predict the resulting labels from earlier observations. Using Sepsis-3 as example, we show that measurement variability limits consensus-based approaches. We distinguish variability in fundamental clinical measurements from implementation variability in derived measurement functions, including suspected infection (SI), organ dysfunction (OD), and sepsis onset. A variance component analysis of an inter-definition comparison identifies SI as primary contributor, followed by sepsis onset and OD. Similar patterns emerge when comparing Sepsis-3 implementations with site-specific expert labels. This disagreement propagates to machine learning: models trained on Sepsis-3 labels significantly underperform expert-trained models by up to 18 AUROC and 13 F1 points against ground-truth labels. Measurement variability has two consequences: Published AI results are difficult to compare because seemingly identical Sepsis-3 labels differ across studies. Discrepancies between Sepsis-3 and expert labels reduce predictive performance on site-specific ground-truth. We show that aligning implementations with expert labels reduces the gap to 3 AUROC points and 2 F1 points, however, there is no unique best definition for diagnostic and prognostic tasks. Thus, transparent reporting of implementations is essential for reproducibility and comparability in AI research.
