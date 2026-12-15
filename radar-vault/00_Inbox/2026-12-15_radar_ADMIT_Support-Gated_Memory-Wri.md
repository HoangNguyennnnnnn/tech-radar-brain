---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18217
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# ADMIT: Support-Gated Memory-Write Admission for Document QA Agents

> Nguồn: https://arxiv.org/abs/2612.18217 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18217v1 Announce Type: new 
Abstract: Document QA agents may reuse unverified intermediate answers in later retrieval and synthesis before checking the final answer. We formalize evidence-based storage decisions as Evidence-Constrained Memory Admission (ECMA) and propose ADMIT to separate answer delivery from automatic reuse. ADMIT checks whether each proposed value appears in reader-visible text and permits at most one reread per proposed write. Values failing this check after rereading are withheld from reusable memory, while original answers remain available as tentative outputs. Across three representative agent designs, ADMIT reduces lexical contamination from 13.67% to zero and scores 5.56 pp above an answer-refusal policy with the same zero contamination under a substring-based metric. In controlled downstream QA tests, evidence-based selection yields mean score gains of 3.50 pp over continued storage and 3.33 pp over randomly withholding the same number of writes. With admission unchanged, source excerpts and retries after initial refusals improve base ADMIT's score by 5.86 and 1.11 pp on average, respectively, in separate tests. The rule transfers across eighteen retrieval and document-processing pipelines and five dataset settings while maintaining zero lexical contamination. These results show ADMIT's potential as an agent memory admission system that preserves tentative answers, controls reuse, and supports downstream QA improvements and practical extensions.
