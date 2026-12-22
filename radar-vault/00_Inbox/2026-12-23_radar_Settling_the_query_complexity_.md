---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31494
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Settling the query complexity of diffusion model sampling

> Nguồn: https://arxiv.org/abs/2612.31494 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31494v1 Announce Type: new 
Abstract: A long line of work has established that diffusion models can efficiently sample from arbitrary distributions $\pi$ with bounded second moment, given approximate access to the scores $\nabla \ln \pi_t$ along a diffusion. Prior works showed that it suffices for the number of score queries to scale linearly in the dimension $d$ of the distribution. A recent lower bound showed there exist distributions for which at least $\widetilde \Omega(\sqrt{d})$ queries are necessary, leaving a quadratic gap.
In this work, we present a diffusion sampler that uses $\widetilde{O}(\sqrt{d})$ queries, closing this gap. This is the first result to achieve provable acceleration over the linear rate for arbitrary distributions.
More generally, our algorithm achieves an optimal trade-off between query complexity and robustness to score error. Specifically, given $\epsilon_{\rm sc}$-accurate scores and a trade-off parameter $\eta\in[1/\sqrt{d},1]$, our algorithm uses $\widetilde{O}(\eta d)$ queries to produce a sample with statistical error $\widetilde{O}(\epsilon_{\rm sc}/\sqrt{\eta})$, and we also prove that this trade-off is tight.
