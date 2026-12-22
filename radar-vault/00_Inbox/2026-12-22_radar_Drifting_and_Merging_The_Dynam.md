---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30866
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Drifting and Merging: The Dynamics of LLM Degeneration

> Nguồn: https://arxiv.org/abs/2612.30866 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30866v1 Announce Type: new 
Abstract: An LLM can continue generating long after its output has stopped making meaningful progress. What determines whether generation continues to develop the text or becomes generic, incoherent, or repetitive? Since Holtzman et al. (2020), much research has focused on decoding and fine-tuning methods to reduce these problems, but how they develop during generation remains poorly understood. We organize these forms of text degeneration through two autoregressive effects: drifting moves the distribution of generated text away from the natural-language distribution, while merging makes predictions from different histories increasingly similar. To test this framework quantitatively, we focus on persistent repetition, whose onset is relatively easy to identify. We call this onset time the collapse time. We define and measure drifting and merging times, $\tau_{\mathrm{drift}}$ and $\tau_{\mathrm{merge}}$, from prompts alone and use them to predict collapse time. Across 16 models, five corpora, and five attention temperatures, a regression using these two timescales explains 93.8% of the variance in mean log collapse time on the fitting data. Guided by this analysis, we propose a simple fine-tuning objective that increases $\tau_{\mathrm{merge}}$. This increases Llama-3.1-8B's geometric-mean collapse time to $5.52\times$ its original value with zero additional data.
