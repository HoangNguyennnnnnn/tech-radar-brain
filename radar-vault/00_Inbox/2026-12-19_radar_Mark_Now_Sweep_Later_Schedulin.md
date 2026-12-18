---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28038
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Mark Now, Sweep Later: Scheduling Context Edits under Prefix Caching in LLM Agents

> Nguồn: https://arxiv.org/abs/2612.28038 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28038v1 Announce Type: new 
Abstract: LLM agents process their full context on each call, and prefix caching makes this affordable: a token behind an unchanged prefix costs 10-50x less than a recomputed one. Agent harnesses still replace old tool results with stubs, but every edit forces the context after it to be recomputed. How often to edit is a hand-set constant, and the evidence conflicts: masking halves a coding agent's cost in one study and raises it in others. No timing rule has yet been compared with the optimal schedule in hindsight on real sessions. Separating marking (what is dead) from sweeping (deciding when to remove them), as CADOC does, makes sweeping a rent-or-buy problem with a changing price. A dead token incurs a cache-read rent at every call, and a sweep pays to recompute everything it retains. We compute the exact optimal schedule in hindsight and propose LazySweep, which sweeps once the rent paid reaches the current price. For full sweeps it is $2(1+\eta)$-competitive, with $\eta$ the price's rise within a cycle, and in steady state it loses only to second order. Across 7,215 sessions and seven price ratios, LazySweep always stays within 6.8% of the optimum, whereas a fixed schedule tuned to each ratio is up to 13.5% off, and CADOC's rule costs up to 19.4% more when results die out of order. In five preregistered live runs on SWE-bench Verified, LazySweep solves as many issues as eager masking and overflow-only sweeping to within 2 points, while eager masking pays 1.6-2.3x as much for input.
