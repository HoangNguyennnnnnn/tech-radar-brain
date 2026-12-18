---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28085
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Closed-Book Thinking: Cutting the Decoding Cost of Long-Context Reasoning with Notes

> Nguồn: https://arxiv.org/abs/2612.28085 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28085v1 Announce Type: new 
Abstract: Long-context reasoning is expensive because every generated token reads the document's key-value (KV) cache, even after the model has found the facts it needs. Shortening the reply removes decoding steps, but every remaining step still reads the whole document. We introduce closed-book thinking, a reading protocol that separates gathering evidence from reasoning over it. A tool call records relevant facts from the document. At call completion, the engine hides the document and skips its KV blocks for all remaining steps. Self-distilled supervised fine-tuning and reinforcement learning with a KV-read penalty teach the model to keep what the answer needs. Across Qwen3.6-27B and Gemma-4-31B, with and without thinking, trained closed-book matches or exceeds vanilla accuracy while reducing modeled decode time. On Qwen3.6-27B in thinking mode, it uses 0.17 times the decode time of vanilla thinking. Under matched cost-aware training, vanilla decoding only shortens replies, whereas closed-book also lowers per-step cost. Document visibility is a dimension of efficient reasoning complementary to reply length.
