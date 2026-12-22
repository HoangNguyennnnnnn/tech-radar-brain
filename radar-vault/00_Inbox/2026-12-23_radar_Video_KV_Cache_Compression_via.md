---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31482
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Video KV Cache Compression via Coverage-Aware Selection

> Nguồn: https://arxiv.org/abs/2612.31482 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31482v1 Announce Type: new 
Abstract: Video transformers store the key-value (KV) vectors of past tokens in a cache to accelerate inference, but for growing inputs such as streaming video, this cache requires substantial memory and computation. Nearby video frames often show repeated content, producing similar KVs whose redundancy should be judged by their effect on the attention output. Existing methods typically rely on individual KV scores or feature similarity, which do not quantify this visual redundancy in terms of the attention output. We therefore evaluate this redundancy through substitution, deriving a pairwise substitution cost from an upper bound on the first-order attention output change when one KV replaces another. Treating this cost as a dissimilarity between KVs, we propose CASK (Coverage-Aware Selection of KVs), a new video KV cache compression method that maximizes coverage, i.e., how well the selected KVs can substitute for the evicted ones. As exactly maximizing coverage is NP-hard, CASK combines a factorized cost with an efficient greedy algorithm based on the monotone and submodular structure of the coverage. Experiments show that, compared to baselines under the same KV cache budget, CASK improves the accuracy of the strongest baseline by up to 10.8% on video understanding benchmarks, and it also improves video generation quality.
