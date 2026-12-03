---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02746
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# CHORD: Rollout-Free Off-Policy Replay of the Denoising Chain for Sample-Efficient Diffusion-Policy Reinforcement Learning

> Nguồn: https://arxiv.org/abs/2612.02746 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02746v1 Announce Type: new 
Abstract: Diffusion Policy Policy Optimization (DPPO) treats the denoising chain as an inner MDP, but its on-policy updates discard every chain after one iteration. This is costly when environment interaction is scarce: on robomimic TRANSPORT with 10 parallel environments, DPPO collapses to 0.05 success. We introduce CHORD (Chain-Held Off-policy Replay for DPPO), which retains the last $H$ iterations of denoising-chain transitions, uses stored per-step log-probabilities as the behavior policy, re-baselines their advantages with the current critic, and stops updates at a KL threshold. CHORD adds no environment interaction or denoising-rollout value estimation. With one fixed configuration across four domains, it reaches 0.52 success on TRANSPORT, improves both scarce SQUARE cells, and raises mean Kitchen-COMPLETE performance at the scarcest budget from 2.02 to 4.00 of 4 subtasks; all three scarce robomimic cells replicate on pre-registered fresh seeds. The remaining completed comparisons show no statistically resolved difference, including dense locomotion. For an ideal importance-weighted estimator, the MSE bound has a roughly $1/H$ variance term and an $(H-1)^2$ squared-staleness term; its large-$H$ stationary approximation gives $H^\star \propto (N\delta)^{-1/3}$ in batch size $N$ and policy drift $\delta$. This ordering is qualitatively supported by depth ablations and diagnostics. CHORD costs $1.24\times$ DPPO wall-clock on TRANSPORT while using identical environment data.
