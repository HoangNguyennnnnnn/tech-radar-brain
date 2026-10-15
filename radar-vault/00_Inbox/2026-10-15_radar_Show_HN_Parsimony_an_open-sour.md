---
type: rss-capture
created: 2026-10-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://parsimony.lasu.dev/
published: "Tue, 13 Oct 2026 19:50:31 +0000"
---

# Show HN: Parsimony – an open-source benchmark for how much code AI models add

> Nguồn: https://parsimony.lasu.dev/ · 📅 Tue, 13 Oct 2026 19:50:31 +0000

Existing benchmarks measure solve rate and token output/cost, but don't punish excess code, which makes a codebase harder to work with in the long term. I wanted to measure this since it matters most for long-term projects. Method: it takes the patches that benchmarks already publish (DeepSWE, SWE-bench Verified, SWE-bench Live) and counts "coding units": syntax elements like statements, calls, names and literals. I didn't use lines of code, so cramming code isn't rewarded. Deleted code is subtracted, so it measures net units. GPT-6 and Claude 5.5 have no public patches yet, so I ran them myself on 3–10 tasks on my own subscriptions (shown as faded circles, not ranked). Any feedback or model contributions are welcome, especially public patch exports for newer models. GitHub: https://github.com/La5u/Parsimony Not affiliated with any of the benchmarks. 
 Comments URL: https://news.ycombinator.com/item?id=50077619 
 Points: 77 
 # Comments: 17
