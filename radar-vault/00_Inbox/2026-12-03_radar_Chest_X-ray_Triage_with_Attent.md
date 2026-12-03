---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02748
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Chest X-ray Triage with Attention-Augmented DenseNet-121: Separating Ranking Gains from Operating-Point Shifts

> Nguồn: https://arxiv.org/abs/2612.02748 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02748v1 Announce Type: new 
Abstract: Automated triage of chest radiographs must flag studies that need review without missing abnormal ones, a setting in which public labels are imbalanced and partly uncertain. We study a binary normal-versus-suspicious formulation on CheXpert and evaluate a DenseNet-121 backbone with convolutional block attention modules after each dense block, combined with contrast-limited adaptive histogram equalization, weighted binary cross-entropy or focal loss, stronger augmentation, and Mixup with CutMix. Across three training seeds, the attention-augmented models trained with focal loss raise sensitivity and F1-score over a plain DenseNet-121 baseline at the default decision threshold. A threshold-independent analysis shows that most of this gain comes from a shift of the operating point rather than from better ranking, since the area under the ROC curve changes only marginally, attention alone does not improve it, and balanced accuracy decreases as specificity falls. We further find that the validation and test splits differ in class balance, which weakens threshold-based model selection, and that Grad-CAM maps of the attention variants are not consistently better grounded in the thorax than those of the baseline. We discuss what these findings imply for evaluating triage models under label uncertainty.
