---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.43345
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# FACET: Leveraging Bidirectional Program Slicing and LLMs for Vulnerability Detection

> Nguồn: https://arxiv.org/abs/2612.43345 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.43345v1 Announce Type: cross 
Abstract: Vulnerability detection in C/C++ code is difficult because vulnerabilities often arise from data-flow and control-flow relationships spanning multiple locations rather than individual statements. While LLMs show promise due to their ability to capture higher-level semantics, existing LLM-based approaches operate on raw function text, forcing models to implicitly infer vulnerability-relevant dependency chains within large, noisy contexts, a limitation that is especially acute on benchmarks like PrimeVul, where vulnerable and patched functions differ by only a few lines. We propose FACET (Forward-And-backward Code Embedding Transformer), a framework that explicitly models dependencies via bidirectional program slicing: backward slices capture the origins and preconditions of program state, while forward slices capture downstream effects and propagation. A fine-tuned LLM encodes both slice types, and cross-attention fuses their representations before CWE classification. We hypothesized that explicit bidirectional dependency modeling would outperform raw-text fine-tuning and retrieval-augmented baselines. We evaluate FACET on PrimeVul across five open-source LLM backbones and find that it consistently outperforms the compared methods, suggesting that the benefits of its slicing-based architecture are not specific to a particular backbone. These results demonstrate that explicit bidirectional program slicing offers a more robust strategy for vulnerability detection than relying on raw code or external retrieval context alone.
