---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23572
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# UniMS: Unified Bidirectional Modeling of Molecules and Mass Spectra

> Nguồn: https://arxiv.org/abs/2612.23572 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23572v1 Announce Type: new 
Abstract: Identifying unknown small molecules from tandem mass spectra and predicting spectra from molecular structures are complementary tasks with conflicting representation requirements: identification benefits from robustness to changing experimental conditions, whereas simulation must capture how collision energy and ionization chemistry alter fragmentation. Existing approaches typically train separate specialist models--often chaining external formula predictors, fingerprint encoders, forward simulators, and generators--limiting information transfer between forward and inverse modeling. We introduce UniMS, a unified bidirectional model that addresses this tension via shared peak-set and molecular-graph Transformers paired with task-specific low-rank adapters. Within one checkpoint and with zero external learned predictors at inference, UniMS performs mass retrieval, formula retrieval, exact-mass forward simulation, and database-free de novo generation both with and without a known chemical formula. Its internal forward simulator closes the loop between forward and inverse modeling: the same simulator generates synthetic exact-mass training spectra for 8.9 million unlabeled molecules and verifies candidate structures at inference alongside peak-atom alignment and an embedded Set-Transformer ranker. On MassSpecGym, UniMS reaches 20.35% Top-10 known-formula and 12.90% Top-10 unknown-formula de novo accuracy, 57.44% full-test mass retrieval Hit@1, and 0.5447 Jensen-Shannon similarity on the simulation challenge, advancing retrieval, leading distribution agreement, and setting new state of the art for database-free structure elucidation. Code is available at https://github.com/Lee612-1/UniMS.
