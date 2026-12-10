---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.13959
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# DTLPAC: Arithmetic Circuit for Scalable Decision-Theoretic Logic Programming

> Nguồn: https://arxiv.org/abs/2612.13959 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.13959v1 Announce Type: new 
Abstract: Decision-theoretic logic programs (DTLPs) provide a declarative framework for knowledge representation and decision-making under uncertainty. They combine the first-order, relational representation of logic programs with the probability, decision, and utility semantics of decision networks. To solve DTLPs, the leading technique is based on knowledge compilation. However, existing solutions scale poorly, as they either compile the full decision theory or enumerate decision strategies exhaustively. To address this, we present DTLPAC, an approximate solver for one-shot DTLPs that reformulates and compiles the expected utility objective into an arithmetic circuit amenable to efficient gradient-based optimization. Furthermore, we develop a $k$-best variant of DTLPAC based on partial compilation to handle large, probability-heavy DTLPs beyond the reach of exact compilation. The experimental evaluation across two benchmark DTLP families shows that DTLPAC outperforms the state of the art, often by several orders of magnitude in runtime and circuit size. Moreover, we find that DTLPAC computes an optimal strategy for all 102 benchmark DTLPs solved by at least an exact solver within 24 hours, nearly four times as many as the state-of-the-art approximate solver.
