---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03418
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# LoopD: Diffusion Drafting for Looped Language Models

> Nguồn: https://arxiv.org/abs/2612.03418 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03418v1 Announce Type: new 
Abstract: Looped Transformers achieve strong performance with compact parameter sizes by repeatedly applying a shared stack of Transformer blocks across recurrent depths. However, they incur higher decoding latency than standard Transformers of comparable parameter size, because every token must pass through all recurrent depths in sequence and the shared weights are accessed again at each depth. Recent pipelined self-speculative decoding methods reduce this latency by drafting tokens from early recurrent states and advancing tokens at different depths in the same batch, but they do not fully exploit shallow loops to draft multiple tokens in parallel, and still spend sequential steps on drafting that could overlap with verification. We therefore present LoopD, a self-speculative decoding framework in which a single shallow loop of the target model, adapted with lightweight low-rank parameters, serves as a diffusion drafter that proposes a block of future tokens in parallel. To keep drafting off the critical path, we embed it in a token-tree scheduler: each block is drafted in the same forward step that advances earlier tokens at deeper recurrent depths, and early-exit predictions from shallow loops are kept as fallback branches, so drafting costs no sequential step and a rejected draft need not stall the pipeline. Under greedy decoding on Ouro-1.4B across five reasoning and coding benchmarks, LoopD achieves up to 5.76$\times$ decoding speedup over autoregressive decoding with bitwise-identical outputs, outperforming LoopSpec and LoopAhead on every benchmark, and reduces the number of sequential recurrence steps per token by up to 8.7$\times$.
