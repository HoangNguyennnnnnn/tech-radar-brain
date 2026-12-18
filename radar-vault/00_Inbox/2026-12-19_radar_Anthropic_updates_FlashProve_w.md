---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/anthropic-updates-flashprove-with-architecture-hiding-and-up-to-256k-c?utm_source=rss
published: "Thu, 17 Dec 2026 00:00:00 GMT"
---

# Anthropic updates FlashProve with architecture hiding and up to 256k context

> Nguồn: https://digestai.news/story/anthropic-updates-flashprove-with-architecture-hiding-and-up-to-256k-c?utm_source=rss · 📅 Thu, 17 Dec 2026 00:00:00 GMT

FlashProve proving throughput reached up to 3,680 tokens/sec per H100 on 1k-token requests, up from 110 tokens/sec. 
The updated prototype now supports context windows of up to 256k tokens in long-context mode. 
New architecture-hiding features let providers obscure specific model architectures within a predefined class. 
Anthropic has released an update to FlashProve, its open-source research prototype that attaches cryptographic proofs to AI model replies to verify they match a committed model without exposing its weights. The new release introduces architecture hiding, allowing providers to obscure the specific model within a defined class of architectures, and supports models like Llama 4 Maverick and NVIDIA's Nemotron 3 Super. Performance improvements include proving throughput up to 3,680 tokens per second per H100 on 1-kiloton requests in the fast variant, up from 110 tokens per second previously. The system now supports context windows of up to 8k tokens in short-context mode or up to 256k tokens in long-context mode, and adds support for bf16 floating-point weight commitments. The protocol relies on the BLAKE2b hash function and remains a research prototype without independent security audits. 
Sources: Anthropic Research
