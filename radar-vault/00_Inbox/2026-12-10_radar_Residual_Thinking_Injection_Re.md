---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14564
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Residual Thinking Injection: Rethinking Soft Token Signals for LLM Reasoning Enhancement

> Nguồn: https://arxiv.org/abs/2612.14564 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14564v1 Announce Type: new 
Abstract: Autoregressive decoding collapses the soft next-token distribution into a single hard token at every step, irreversibly discarding the model's uncertainty about alternative continuations. Recent training-free methods such as Soft Thinking re-inject this signal by replacing the \emph{input embedding} with a soft mixture $\esoft$ and use an entropy-based stopping rule. We center the mixture on the emitted embedding to obtain the \emph{uncertainty differential} $\D = \esoft - \ehard$. Our method, \textbf{Residual Thinking Injection} (\ours{}), adds $\alpha\D$ to the post-attention residual stream of the first transformer block on the next decoding step. The differential carries two components at once: a direction, pointing away from the committed token toward the suppressed alternatives, and a self-scaling magnitude. In argmax-anchored probes, $\dnorm$ correlates with top-$K$ entropy (Pearson $r{=}0.93$--$0.96$ across four model conditions). \ours{} uses one development-tuned scalar $\alpha$ and requires no entropy threshold. Across five seeds, AIME2025 pass@8 improves by $6.67$--$10.00\pp$ on three Qwen3 sizes using coefficients selected on MATH500 development data. We also observe gains on MATH500 and IFEval, including $5.0\pp$ and $3.3\pp$ on Llama-3.2-3B, respectively. https://github.com/TomySu404/ResidualThinking_Injection
