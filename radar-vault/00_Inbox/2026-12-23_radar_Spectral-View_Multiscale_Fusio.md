---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31807
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Spectral-View Multiscale Fusion for Open-Set ECG Classification Using Only Known Classes

> Nguồn: https://arxiv.org/abs/2612.31807 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31807v1 Announce Type: new 
Abstract: An electrocardiogram (ECG) classifier may assign a familiar label to a pattern absent from its training set. We study how to reject such inputs using only known classes for training, model selection and threshold calibration. Our network partitions each lead into a retained Fourier reconstruction and its residual. Separate encoders capture the two signals, and an outer product models their feature interactions. We evaluate the network on four public ECG datasets and separate the effects of training from those of rejection. On a deduplicated CPSC2018 split with three classes held out, the full model achieved a macro-F1 of 68.61 $\pm$ 3.37% over three seeds, compared with 68.48 $\pm$ 4.03% for continued cross-entropy training. On identical checkpoints, OpenMax increased unknown recall from 24.86% to 33.69% over maximum softmax probability, while the false rejection rate for known records rose from 10.43% to 10.64%. On PTB-XL, with disjoint patient identifiers, macro-F1 averaged 60.77 $\pm$ 0.83% over ten seeds. The model detected only 17.20 $\pm$ 2.45% of held-out hypertrophy records. These results highlight the value of measuring unknown recall alongside aggregate F1 when evaluating open-set ECG classifiers.
