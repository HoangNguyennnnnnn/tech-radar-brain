---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32271
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Lock Settled Tokens: Accelerating Continuous Diffusion Language Models by Decoupling State Evolution from Recomputation

> Nguồn: https://arxiv.org/abs/2612.32271 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32271v1 Announce Type: new 
Abstract: Continuous diffusion language models such as Embedded Language Flows (ELF) incur high inference cost by repeatedly processing the full sequence with a bidirectional Transformer. Since discrete tokens emerge only at the end of sampling, no observable signal indicates which computation can be reused. We find that first-step conditioning representations remain reusable in summarization, whereas generated positions stabilize at markedly different steps. We therefore propose Lock Settled Tokens (LST), a training-free method that decouples continuous state evolution from Transformer recomputation. LST reuses first-step conditioning representations, locks generated positions once their predictions stabilize, and packs remaining active positions; locked states bypass the Transformer yet keep evolving under the sampler. Across three ELF scales, LST raises OpenWebText throughput by 1.27x-1.39x while lowering perplexity. On XSum, LST with sequence slicing reaches 5.26x the throughput of full recomputation and improves ROUGE-L from 27.59 to 28.12. LST also complements reduced-step sampling and accelerates speech-conditioned generation by 7.48x-11.03x.
