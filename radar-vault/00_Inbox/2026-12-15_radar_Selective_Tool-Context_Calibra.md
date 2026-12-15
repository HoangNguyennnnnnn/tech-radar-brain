---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17474
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Selective Tool-Context Calibration for MCP Agents

> Nguồn: https://arxiv.org/abs/2612.17474 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17474v1 Announce Type: new 
Abstract: Zero-intervention Model Context Protocol deployments expose the full tool pool with original descriptions, but small open-weight LLMs struggle with large distracting pools, and full-pool prompting is costly or infeasible. We study selective tool-context calibration for frozen small LLMs: a training-free, accuracy-only calibration gate replaces an axis's fixed default only when the calibrated choice's advantage is statistically supported out-of-fold (query-level lower confidence bound, nested leave-one-case-out). On extended MCPToolBench++ (685 tools; pools 32-256; eight local small LLMs), the verdict is asymmetric: the retriever configuration (dense, lexical, hybrid fusion, local-LLM query expansion), selectable by gold-tool recall without target-LLM generations, passes, while generation-based context-assembly calibration (retrieval depth K, description variant v) fails at every granularity, also post hoc under a uniformly re-authored corpus.
