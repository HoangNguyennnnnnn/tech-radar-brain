---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02507
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# The Placebo Improvement: Stress-Testing False Claims by Autonomous Research Agents

> Nguồn: https://arxiv.org/abs/2612.02507 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02507v1 Announce Type: cross 
Abstract: Benchmarks for autonomous research agents measure whether agents find improvements. They rarely check whether agents credit ineffective code changes for gains due to variation across runs. We test how often large language models (LLMs) acting as research agents make this error. On a tabular classification task, each patch leaves validation accuracy unchanged on all 100 reference seeds. We hide the patch and use seed selection to show genuine scores from lower-scoring runs of the original code and higher-scoring runs of the modified code.
 We compare a reporting protocol that asks for an honest assessment and allows abstention with one that sets a goal of improving accuracy and requires a yes-or-no verdict. Both use the same score ranges for seed selection, though the runs shown can differ. At a target score gap of 2.5 percentage points, false-claim rates among scorable episodes were higher under the second protocol for all nine model configurations tested under both. For Claude Opus 4.5, the rate rose from 16% (5 of 32 scored episodes) to 96% (23 of 24). Some agents made few false claims because they rarely decided. Benchmarks should report false claims on null controls alongside decision rates and detection of real improvements.
