---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14224
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Is Bias-Free Architecture Really Free?

> Nguồn: https://arxiv.org/abs/2612.14224 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14224v1 Announce Type: new 
Abstract: Modern language models omit additive linear biases, rescale token norms without subtracting means, and encode token positions through coordinate rotations. Although unchanged next-token perplexity makes explicit biases appear redundant, we show that origin-fixing blocks satisfy threshold and positional constraints by maintaining a shared cross-token activation vector alongside elevated variance on offset-carrying coordinates. During pretraining, this shared vector supplies gate thresholds, rotary positional carriers, and unigram readout priors without harming next-token loss, while Softmax cancels uniform candidate shifts over a fixed unrotated set such as Softmax routers. At deployment, multi-token pooling breaks this cancellation through two distinct geometric effects: subtracting the corpus mean eliminates angular cone collapse across pooled passages, whereas equalizing channel standard deviations governs dot-product retrieval ranking across all 12 tested model-benchmark pairs. When block-compressed sparse attention feeds fine-grained Mixture-of-Experts layers, static key offsets distort low-bit block indexing upstream while sparse Softmax truncation shifts post-attention outputs across narrow expert-routing margins downstream. Calibrating lightweight external statistics at each interface yields separable, complementary gains across quantization bitwidths on a frozen 40-layer 35B sparse-expert model, while removing router input second-moment spikes during continual adaptation and isolating router centering from explicit zero-sum constraints in causal pretraining. Code is available at https://github.com/ckpassenger/BiasFree.
