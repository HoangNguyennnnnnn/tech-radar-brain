---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19275
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Measuring Rare Events with LLM Judges: Challenges and Practical Mitigations

> Nguồn: https://arxiv.org/abs/2612.19275 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19275v1 Announce Type: new 
Abstract: Large platforms use LLM judges and sampled human review to monitor rare events, but limited review budgets can make prevalence estimates hard to interpret. We study a common workflow that scores traffic and reviews samples of flagged and unflagged items, quantifying how sampling, annotation discrepancies, and judge performance affect weekly estimates and comparisons over time. In an illustrative base case, uncertainty about missed events accounts for over 99\% of sampling variance, giving a 37\% relative standard error despite a million scored items, and nominal 95\% intervals cover prevalence only 26\% of the time. We examine three mitigations: allocating review using auxiliary classifier scores, pooling unflagged reviews across weeks, and intervals that account for unobserved misses. We highlight their benefits and limitations, helping practitioners plan review budgets and interpret rare-event metrics.
