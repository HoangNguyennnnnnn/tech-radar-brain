---
type: rss-capture
created: 2026-11-21
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://developer.nvidia.com/blog/co-designing-sparse-attention-for-efficient-long-context-inference/
published: "2026-11-17T00:45:30Z"
---

# Co-Designing Sparse Attention for Efficient Long-Context Inference

> Nguồn: https://developer.nvidia.com/blog/co-designing-sparse-attention-for-efficient-long-context-inference/ · 📅 2026-11-17T00:45:30Z

Agentic workloads, long documents, and large codebases are pushing context lengths from tens of thousands of tokens to hundreds of thousands. At those lengths,... Agentic workloads, long documents, and large codebases are pushing context lengths from tens of thousands of tokens to hundreds of thousands. At those lengths, attention becomes the most expensive part of a transformer layer. Dense attention scores every query against every key, so its cost per query grows with the context length N, and at 128K tokens it can take most of the prefill time in a… 
 Source
