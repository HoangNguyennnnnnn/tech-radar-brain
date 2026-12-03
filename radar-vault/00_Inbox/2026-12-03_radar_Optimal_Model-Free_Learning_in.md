---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02786
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Optimal Model-Free Learning in Average-Reward MDPs via Bellman Sharpness

> Nguồn: https://arxiv.org/abs/2612.02786 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02786v1 Announce Type: new 
Abstract: We study model-free policy learning in average-reward MDPs with a generative model. Our algorithm finds an $\varepsilon$-optimal policy using $\tilde{O} \big(SA\big[(\|h^{\star}\|_{\mathrm{span}}+1)\varepsilon^{-2} + \kappa^{2}\varepsilon^{-1}\big]\big)$ samples and $O(SA)$ space, where $\|{h^\star}\|_{\mathrm{span}}$ is the span of an optimal Bellman solution and $S,A$ are the state and action space sizes. Here $\kappa$ is the condition number appearing in a Bellman sharpness condition that bounds distance from the Bellman solution set in terms of the Bellman residual. We show that Bellman sharpness is related to many common MDP complexity measures. For MDPs with uniform mixing times bounded by $t_{\mathrm{unif}}$, we have $\kappa \leq O(t_{\mathrm{unif}})$, yielding the first minimax-optimal model-free algorithm for this well-studied class when $\varepsilon \leq t_{\mathrm{unif}}^{-1}$. We further show that $\kappa$ is bounded by a uniform deviation time in any unichain MDP, and also under classical multistep span contractivity. The Bellman sharpness conditioning can additionally be bounded in an instance-specific way for any fixed weakly communicating MDP, implying instance-dependent span-based rates for small $\varepsilon$. Our algorithm improves existing model-free approaches with reference-based variance reduction, requires no prior knowledge of complexity parameters, and is adaptive to the value of the Bellman sharpness conditioning. Further demonstrating the broader applicability of Bellman sharpness, we show it also implies geometric nonasymptotic convergence guarantees with exact Bellman evaluations for both relaxed value iteration and a restarted Halpern iteration.
