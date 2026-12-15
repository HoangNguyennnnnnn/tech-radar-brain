---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17348
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# The Answer Is Always First, and That Is Where Small Models Are Weakest: Position Bias in LLM Tool Selection on MetaTool Task2

> Nguồn: https://arxiv.org/abs/2612.17348 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17348v1 Announce Type: new 
Abstract: Tool selection asks a model to pick the tool that fits a user request, or to answer that none does. Every request passes through it before any work is done. MetaTool Task2 is a widely used benchmark for that decision. In every released row the correct tool is the first of ten candidates; GPQA Diamond has been reported to fix its answer the same way (Xu et al., 2026). If the answer never moves, the benchmark cannot distinguish a model that reads the request from one that always names the first candidate. Either would score well. We tested this by moving the correct tool through every list position. Four open-weight models, Qwen3-0.6B to Qwen3-4B, were evaluated on the 200 English requests that have a correct tool, once under free decoding and once restricted to the listed answers. However, the models do not fail in this way. With the correct tool last, they name the first-listed tool at most 7.5% of the time. The effect runs the other way: accuracy is lowest when the correct tool comes first, and moving it off the top raises accuracy in 7 of 8 model and decoding combinations, by as much as 23.3 points (95% CI [17.9, 28.6]) for Qwen3-0.6B. At the first position the models both name no tool more often and name correct tools less often, in 6 of them. The released ordering understates tool selection rather than inflating it. Permuting the tools barely changes how often a model declines to answer, but our design cannot say whether abstention is sensitive to position: the no-tool option stayed where the benchmark puts it, and a flat rate is what we would expect either way. Position effects elsewhere have been reported to favor the first option (Sun et al., 2025; Sneh et al., 2025). Here it is the worst one. Whether a model favors the top of the list or is penalized by it cannot be carried over from another model.
