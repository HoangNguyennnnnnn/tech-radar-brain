---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12290
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# textGrain: Entropy-Calibrated Watermarking for Language Model Text

> Nguồn: https://arxiv.org/abs/2612.12290 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12290v1 Announce Type: new 
Abstract: Text watermarking enables the detection of model-generated text by embedding a statistical signal during generation. A central challenge is to achieve reliable detection while preserving generation quality and diversity. We introduce textGrain, an unbiased watermarking method that balances detection power and generation diversity through a continuously adjustable budget for entropy reduction. The method is entropy-calibrated by specifying the allowable entropy reduction at each token position as a fraction of the original next-token sampling entropy. We formulate watermarking as entropy-regularized optimal transport where the regularizer is the reduction in sampling entropy, which equals the mutual information between the sampled token and keyed pseudorandomness. This formulation directly connects the watermark signal used for detection to the reduction in sampling randomness. To reduce computational cost, we develop a construction based on vocabulary blocks and integrate it with speculative sampling. Our experiments demonstrate competitive trade-offs between detection power and generation diversity across a range of settings.
