---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18054
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# RefCompiler: Compiling Declarative Specifications over Opaque Data References for Tool-Augmented LLM Agents

> Nguồn: https://arxiv.org/abs/2612.18054 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18054v1 Announce Type: new 
Abstract: Tool-augmented large language model (LLM) agents increasingly query structured tabular databases to generate interactive visualizations and analytical reports. However, achieving faithful data-bound artifact synthesis remains difficult because existing pipelines either copy raw tables through the token stream or execute unconstrained code in privileged containers. We propose RefCompiler, a reference-mediated compilation framework that enables exact, sandbox-free artifact synthesis over opaque data handles at constant prompt complexity in row count. Specifically, tool outputs remain in a session-scoped store behind unguessable handles exposing only compact column-schema digests, while the model authors declarative specifications and derivations in a total columnar language. An in-process compiler resolves authoring errors via privacy-preserving source-mapped diagnostics and lowers verified specifications one-way into target renderers without returning cell payloads to the model. Across multi-domain benchmarks and four LLM tiers, RefCompiler attains 97.9% exact numerical fidelity with zero transcription drift, cuts context tokens by up to 99.3%, and prevents cell-level prompt injection without container overhead.
