---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.45641
published: "Wed, 30 Dec 2026 00:00:00 -0500"
---

# Did My Change Break the Agent? How Often Single-Run Testing Gets It Wrong

> Nguồn: https://arxiv.org/abs/2612.45641 · 📅 Wed, 30 Dec 2026 00:00:00 -0500

arXiv:2612.45641v1 Announce Type: new 
Abstract: Teams that build LLM agents change prompts, tools, and models constantly, and often judge a change by running a benchmark once before and once after. We measure how often that judgment is wrong. On $\tau$-bench 2.0 retail, we ran an agent, an unchanged copy of it, and 13 realistic changes 10 times each, and repeated most of the study on a second, open-weight model: 28,500 graded conversations in all. With a 2-point threshold, a single before/after comparison called 52-73% of do-nothing changes a gain or a loss. A larger threshold made fewer such errors but missed most small real gains. Comparing totals also misses regressions confined to one task type, and more runs do not help. In simulations calibrated to our runs, a test on totals caught such regressions about 5% of the time, which is its false-alarm rate. We evaluate a sequential gate that tests every task type after each run. In the larger types it caught large planted regressions 96-100% of the time, and its detection limit depends more on the number of tasks per type than on the number of runs. One of the changes helped one model and hurt the other. We release all conversations, per-task results, estimated effects, and code as a testbed for change-testing methods.
