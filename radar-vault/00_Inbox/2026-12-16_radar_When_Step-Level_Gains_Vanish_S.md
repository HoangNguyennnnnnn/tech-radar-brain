---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19754
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# When Step-Level Gains Vanish: Serving Limits of Self-Speculative Decoding and Conditional Recurrence in a Hybrid Block-Diffusion MoE

> Nguồn: https://arxiv.org/abs/2612.19754 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19754v1 Announce Type: new 
Abstract: In overlap-scheduled, shared-cache relaxed self-speculative serving ($\delta=0.60$), step-level microbenchmark and teacher-forced local gains fail to transfer to free-running trajectory outcomes. We study this gap using TRIDENT on Clover-35B-A3B-Preview, a hybrid block-diffusion Gated Delta Network and GQA MoE model in Official Clover SGLang. First, because the 17-token causal verifier evaluates 100% of candidate blocks, drafter-only adaptation cannot shift target marginals beyond $\delta=0.60$, while standard length-normalized preference optimization co-inflates shared-prefix loops. Merging Speculation-Consistent Alignment into the verifier and contracting a co-distilled 16-token drafter (TRIDENT-2G, $\gamma=0.25$) lifts forced steady decode by 19.7%, yet real-trace accepted length (~6.4) is invariant: a 4.2% five-boot holdout wall-time cut (-7.6% $2\times\text{H200}$ DP dev wall) tracks trajectory conciseness, with no statistically detectable holdout accuracy change (68.9% to 71.1% micro, $N=318$, McNemar $p=0.36$). Second, zero-writeback recurrence (TRIDENT-3G) lowers teacher-forced 32-token block NLL (+0.0275 nats), yet 1-token boundary deployment incurs host-sync stalls and $1-(1-\hat{p}_B)^B$ batch escalation (mitigated at $B=32$ via sub-batch compaction), while early divergence, execution-path drift, and budget-exhaustion losses leave holdout accuracy unchanged.
