---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/voyage-ai-releases-ilogs-llm-compression-tool-for-agent-logs?utm_source=rss
published: "Wed, 16 Dec 2026 01:42:12 GMT"
---

# Voyage AI releases ilogs LLM compression tool for agent logs

> Nguồn: https://digestai.news/story/voyage-ai-releases-ilogs-llm-compression-tool-for-agent-logs?utm_source=rss · 📅 Wed, 16 Dec 2026 01:42:12 GMT

ilogs compresses agent logs at 10x ratio in minutes on one GPU, 138x faster than prior neural baseline 
Based on a pruned 13-layer Qwen3-0.6B model fine-tuned on 5.9B tokens, released on Hugging Face 
Archives are lossless and cross-platform identical; tool is open source on GitHub 
Voyage AI has released ilogs, a Python and command-line package that uses a pruned language model to compress text logs much faster than previous LLM-based methods. ilogs pairs a 13-layer model derived from Qwen3-0.6B-Base with an arithmetic coder and several engine-level optimizations: speculative unzipping with draft tokens, segment-level parallelism, integer-only kernels, and automatic side streams for timestamps, UUIDs, and other structured fields. On a benchmark of coding-agent sessions and Wikipedia slices, ilogs reaches a 10x compression ratio in minutes on one GPU, compared with more than a day for the fastest prior neural compressor that achieved the same ratio. The best classical compressor, paq8px, is still faster, but ilogs beats it on ratio. Archives are bit-for-bit identical across GPU and CPU platforms, including Apple Silicon. The project releases two models on Hugging Face: ilogs-lm (13 layers) and ilogs-lm-long (20 layers, longer context). Both were fine-tuned on 5.9 billion tokens from 65 public sources emphasizing agent logs. Voyage AI frames ilogs as a first step toward an open-source agent monitorability effort aimed at AI safety and security. 
Sources: Tom's Hardware , blog.voyageai.com
