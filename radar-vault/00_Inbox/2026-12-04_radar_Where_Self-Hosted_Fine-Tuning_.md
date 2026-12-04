---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03778
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Where Self-Hosted Fine-Tuning Overtakes Frontier In-Context Learning: A Measured Crossover on a Bounded Classification Task

> Nguồn: https://arxiv.org/abs/2612.03778 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03778v1 Announce Type: new 
Abstract: When does a self-hosted fine-tuned model become cheaper than a frontier API at comparable task accuracy? We measured classification accuracy, training and serving costs, latency, and prompt-cache behavior on a bounded OpenOrca workload. A Llama-3.1-8B LoRA adapter trained on an owned laptop in 6.1 hours using 191 Wh of CPU and GPU package energy. It answered 814 of 949 classification items correctly, compared with 805 for Claude Sonnet 5.5 given a 4k reference manual (paired difference +0.9 percentage points, 95% bootstrap interval -1.4 to +3.3). The frontier model answered 746 correctly without the manual and 765 with its seven formatting rules alone; the rules-only prefix fell below the provider's caching minimum and so cost more per request than the warm-cached manual. At the study's full-utilization laptop allocation, the adapter recovered its fixed machine cost after 4,255 queries against the cached manual and 7,333 against the no-document comparator. A dedicated server at 1% utilization had no finite crossover against the cached manual. Increasing the manual from 4k to 64k produced no aggregate classification gain on 200 matched items while cached cost rose 7.6-fold. Median time to first token was 0.38 s for the adapter and 1.44 s for the frontier arm; when labels changed after deployment, the adapter kept the old answers on 83 to 88 percent of changed records while the frontier arm followed an updated manual. We release the test inputs, per-record predictions, cost calculations, and offline scoring code.
