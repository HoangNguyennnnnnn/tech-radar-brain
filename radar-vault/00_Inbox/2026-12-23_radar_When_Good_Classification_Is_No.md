---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31431
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# When Good Classification Is Not Enough: Evaluating Calibration and Predictive Reliability of Frozen Pathology Foundation-Model Features Under Cohort Shift for ILC vs IDC Classification

> Nguồn: https://arxiv.org/abs/2612.31431 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31431v1 Announce Type: new 
Abstract: Two common breast cancers, invasive lobular carcinoma (ILC) and invasive ductal carcinoma (IDC), can be distinguished from tissue images. But a model that distinguishes them well is not necessarily one whose confidence can be trusted. We examine how these two qualities behave on new patients, and why evaluating one without the other can give an incomplete picture of a model's performance. We trained classifiers on frozen features from two pathology foundation models (UNI2-h and Virchow2) and an ImageNet-pretrained ResNet-18 using TCGA-BRCA (348 patients), then evaluated them without retraining on an independent CPTAC-BRCA cohort (106 patients). Phikon-v2 was excluded because its pretraining data overlap with both cohorts. Both foundation models retained strong discrimination on CPTAC-BRCA (AUROC 0.88-0.92), but their confidence behaved differently: UNI2-h showed substantial calibration degradation, while Virchow2 remained closer to its development-cohort performance. A prior-odds adjustment using the new cohort's class prevalence improved calibration across the evaluated pipelines, while changing how image patches were selected also affected prediction reliability. By examining discrimination, confidence, and image processing together, this work offers an evaluation framework for assessing when pathology AI predictions can be trusted under cohort shift. We also release the evaluation code and a decoder that recovers 56 slides that standard tools could not read.
