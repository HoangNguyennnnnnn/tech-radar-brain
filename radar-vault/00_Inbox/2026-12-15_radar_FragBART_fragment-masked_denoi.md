---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17958
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# FragBART: fragment-masked denoising for molecular generation with SAFE

> Nguồn: https://arxiv.org/abs/2612.17958 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17958v1 Announce Type: new 
Abstract: Chemical language models for molecular generation have largely relied on atom-level string representations, while fragment-aware models remain comparatively limited. Here we introduce FragBART, to our knowledge the first encoder-decoder molecular generator pretrained on Sequential Attachment-based Fragment Embedding (SAFE) strings using whole chemical fragments as the masking unit of a denoising objective. Across 75 models spanning 25 corruption settings, we show that unconditional generation depends critically on exposing the model to fully masked encoder inputs during training: without this exposure, raw Frechet ChemNet Distance (FCD) is 15- to 84-fold worse. Under a shared evaluation protocol, FragBART reproduces 61% fewer training molecules and yields 21% more genuinely novel molecules than a SAFE decoder-only model trained on identical data, with no detectable difference in raw FCD after correction for multiple comparisons. However, direct reconstruction experiments reveal that the fragment-level objective does not produce strong fragment-level competence. Withheld fragments are recovered only 5-19% of the time, approximately twice a cross-molecule permutation baseline, while complete molecules are almost never reconstructed and validity increases as more of the input is masked. These results indicate that fragment-masked denoising primarily learns a prior over whole molecules rather than a reliable fragment-infilling capability. More broadly, they show that a chemically meaningful denoising objective does not necessarily produce the chemically meaningful capability it appears to train.
