---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30710
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Baton: Cross-Model Cache Reuse for Hybrid Language Models

> Nguồn: https://arxiv.org/abs/2612.30710 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30710v1 Announce Type: new 
Abstract: Reusing a prefix across hybrid language models requires transferring recurrent memory alongside attention keys and values. We introduce Baton, a translator for complete hybrid caches across models with different depths and recurrent-state geometries. Baton initializes a bilinear state map from token-level correspondences and refines it with anchored alternating least squares, alongside ridge maps for attention and convolution caches. All maps are fitted on unlabeled text with frozen language models and no gradient descent. Across four directions among Qwen3.5-4B, 9B and 27B, Baton retains 70--96% of the native prefix benefit in next-token loss and recovers 73--89% of the F1 gained by reading a document. In H200 latency benchmarks with resident source caches and maps, handoff takes 9--29% of target prefill time at 128K tokens. Code is available at https://github.com/Wendysigh/Baton.
