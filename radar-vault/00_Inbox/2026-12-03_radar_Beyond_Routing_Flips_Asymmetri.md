---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02954
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Beyond Routing Flips: Asymmetric Silencing, Phase Bifurcation, and Bitwise-Exact Diagnosis of MoE Reinforcement Learning

> Nguồn: https://arxiv.org/abs/2612.02954 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02954v1 Announce Type: new 
Abstract: Prior work links train-inference mismatch to RL instability and MoE routing flips, yet leaves open how much mismatch survives routing replay, how upstream BF16 divergence interacts with PPO clipping at fixed weights, and why larger mismatch acts non-monotonically online. Using a bitwise-exact reference across three MoE families (16-48 layers) and 15 GRPO runs, we quantitatively resolve all three questions. Our row-scaled Ozaki integer reference reduces BF16 routing flips from 40.4% on OLMoE-1B-7B (16L), 59.7% on DeepSeek-V2-Lite (26L), and 95.8% on Qwen3-30B-A3B-Base (48L) to 0.000% ($|\Delta\mathrm{ppl}| \le 0.04\%$), with zero divergence across RTX 4090, A100, H100, and 4.87M online RL tokens; full-layer integer KV caching speeds its A100 decoder $14.16\times$ (223.5 to 15.6 s, 0/788.6M BF16 diffs). When mismatch enters clipped GRPO ratios, PPO clipping--not ratio reweighting alone--induces asymmetric silencing that suppresses high-entropy positive-advantage signal ~2:1 over negative signal (-3.17% vs. -1.66%, driven by 3,427 unclipped $A < 0, r>1.2$ tokens; 100/100 batches). Routing flips cascade $14.7\times$ across depth yet explain ~70% of silencing, leaving a ~30% zero-flip floor beyond single-step routing replay; paradoxically, low-entropy tokens flip routes more (48.3% vs. 42.1%) with 0.00% silencing, and silencing peaks at prefill position 0 (1.09%) rather than sequence tails. Finally, warm AdamW curvature damps step-50 parameter shifts $4.6$--$14.5\times$ below cold-start probes, and online rollouts decouple local clipping from endpoints: native logged runs over-sharpen in 3/3 seeds (exploratory -2.58 pp, 74.5% of the net drop on solidly solvable items), while $10\times$ heavier noisy clipping blocks sharpening in 3/3 seeds, producing an orthogonal phase bifurcation and a null preregistered interaction (+0.20 pp, 90% CI [-5.60, +6.00]).
