---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.38557
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# An EEG foundation model trained on 250,000 hours of clinical recordings from a single epilepsy center

> Nguồn: https://arxiv.org/abs/2612.38557 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.38557v1 Announce Type: new 
Abstract: Electroencephalography (EEG) is central to diagnosing epilepsy and other neurological diseases, yet laborious to read and only moderately reproducible between experts. Foundation models could ease this burden by learning one representation reusable across many clinical tasks. Existing models, however, are limited in pretraining scale, rely on EEG-specific architectures and are often evaluated on data seen in pretraining. We pretrained a generic hierarchical vision transformer (EPI-250K), without EEG-specific tokenizers, by joint-embedding prediction on about 250,000 hours of clinical EEG from 8,352 patients at one epilepsy center, to our knowledge the largest single-site EEG pretraining corpus. Montages were reduced to six regional averages, each encoded separately and located by scalp coordinates. EPI-300K added 50,000 hours of generated paroxysmal EEG. Both models were evaluated frozen against five open foundation models on 21 public tasks unseen in pretraining. Both models exceeded the strongest comparator REVE in mean balanced accuracy (0.531 and 0.533 vs 0.528), and together had the highest AUROC on 5/9 clinical tasks, most clearly for Parkinson disease (0.802 vs 0.772). EPI-250K retained 93% of full-montage accuracy with one electrode (REVE 90%), and both models encoded less patient identity (0.59 and 0.62 vs 0.92). Generated data improved seizure discrimination (AUROC +0.053, P=0.001) as much as oversampling the real events from which they were generated. A generic transformer pretrained at single-site scale is competitive with specialized multi-site EEG models and generalizes across institutions. Raising the share of rare paroxysmal events in pretraining strengthens their encoding. The representation is a plausible basis for epilepsy diagnosis, seizure annotation and prognosis in neurodegenerative disease. We release the weights, evaluation framework and preprocessing tools.
