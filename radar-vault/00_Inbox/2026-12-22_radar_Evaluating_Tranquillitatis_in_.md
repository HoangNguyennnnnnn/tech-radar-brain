---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29956
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Evaluating Tranquillitatis in Omega-1B: Whole-Book Prediction and Exact Recall with 2 KiB of State per Stream

> Nguồn: https://arxiv.org/abs/2612.29956 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29956v1 Announce Type: new 
Abstract: We evaluate whole-book prediction and exact recall in Omega-1B, which retains 2 KiB of history per stream. Between 2 billion and 10 billion continuation targets, pooled loss fell from 2.71052 to 2.33277 bits per byte (BPB) on 100 PG-19 test books and from 2.72016 to 2.33394 on 24 screened books. Every book improved. On 1,283 reserved LAMBADA examples, exact completions rose from zero to one. The last 32 tokens sufficed for that answer. Changing a digit 4,096 tokens before a query altered the output distribution in all 144 synthetic pairs. The later model answered both versions correctly in zero pairs on its own and 112 pairs with explicit records. In a separate comparison, six models with about 2.55 million parameters each saw the same 524,288 training targets. On 192 new documents, Omega and RWKV-7 had the two lowest pooled BPB values (2.6121 and 2.6532).
