---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.11742
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Reflex-Guard: A Low-Latency Guardrail for LLM Prompt Safety Using Dense Semantic Embeddings

> Nguồn: https://arxiv.org/abs/2612.11742 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.11742v1 Announce Type: cross 
Abstract: Large Language Models (LLMs) deployed in real-world applications face prompts crafted to bypass their safety controls. Generative guardrails, such as LLM-based moderators and cloud moderation APIs, detect adversarial content but add hundreds of milliseconds per request and, in the cloud case, route user text to third parties. A compact sentence-embedding classifier avoids these costs, but where it succeeds and fails, and how many false alarms it raises, have not been measured. In this paper, we propose Reflex-Guard, a guardrail that combines jailbreak-aware preprocessing, a 33M-parameter BAAI General Embedding (BGE) encoder, and a lightweight binary classifier. The key idea is that harmful intent remains semantically detectable even when adversarial transformations change surface-level tokens, provided obfuscation such as Base64-encoded payloads is normalized before embedding. We train Reflex-Guard on 26,000 prompts drawn from five sources and evaluate it on 4,568 held-out prompts plus 220 adversarial samples, with all harmful test sources excluded from training. HistGradientBoosting reaches 95.9% recall at a 6.2% false-positive rate with 69.8 ms mean end-to-end latency. The source code and implementation details are publicly available at https://github.com/istiaque010/reflex_guard.
