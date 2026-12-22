---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29580
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Cannot Forget, Cannot Stop: Rounding to Nearest Stalls the Recurrent State of Hybrid Reasoning Models

> Nguồn: https://arxiv.org/abs/2612.29580 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29580v1 Announce Type: new 
Abstract: Serving engines such as vLLM often store the recurrent state of hybrid language models in bf16 to save memory. On problems from recent math competitions, all ten reasoning models we test hit the token limit more often with bf16 than with fp32. At budgets up to 32K tokens, accuracy drops by up to 9.2 points where vLLM defaults to bf16 and 20 points when bf16 is chosen manually or via deployment recipes. The cause is rounding to nearest, which stalls updates smaller than half a unit in the last place (0.5 ULP). The Gated DeltaNet models we study lose state decay in their slowest heads, while Nemotron's Mamba-2 models lose small writes. We reproduce the failure in fp32 by skipping only the stalled updates and reverse it in bf16 by rounding only those updates stochastically. In our main experiments, bf16 with stochastic rounding matches fp32, as does our deterministic fp32-scale format on Gated DeltaNet. In practice, heavy load can mask the failure because vLLM rebuilds the state from tokens after preemption.
