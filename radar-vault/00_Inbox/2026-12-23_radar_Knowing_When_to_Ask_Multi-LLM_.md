---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31608
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Knowing When to Ask: Multi-LLM Disagreement for Biomedical Mapping Review

> Nguồn: https://arxiv.org/abs/2612.31608 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31608v1 Announce Type: new 
Abstract: Assessing the quality of concept mappings to the Observational Medical Outcomes Partnership (OMOP) Common Data Model using the five mapping-relation categories of the Simple Standard for Sharing Ontological Mappings (SSSOM) requires expert judgment, making large-scale assessment difficult. We investigate large language models (LLMs) for this task through a selective-prediction framework, using a benchmark of 220 expert-graded mappings. We find that the strongest individual model (Claude, 80.9% accuracy) performs at least as well as a four-model jury (77.3%), with near-identical semantic cost-weighted Cohen's $\kappa$ (0.840 vs. 0.835). This pattern holds across five cost matrices. For this mixed-capability panel under the tested token budget, majority voting did not improve accuracy over its strongest member. We also find that disagreement among models, measured by vote margin, provides a stronger signal for selective abstention than verbalized confidence, retaining higher selective accuracy at matched coverage (e.g., 0.87 vs. 0.80 at 80% coverage). However, this in-sample advantage did not survive held-out threshold selection, limiting conclusions about its practical effectiveness. These findings suggest that model disagreement may help prioritize mappings for expert review, although larger datasets are needed to establish its reliability. We contextualize the results using inter-curator agreement ($\kappa$ = 0.617 on 34 overlapping mappings) and release the benchmark, prompts, cost matrix, and analysis code at https://github.com/haderinko/IEEE-BIBM#citation.
