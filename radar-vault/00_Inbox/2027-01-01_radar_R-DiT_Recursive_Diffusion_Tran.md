---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.48479
published: "2026-12-31T00:00:00.000Z"
signal: hf 23
---

# R-DiT: Recursive Diffusion Transformers

> Nguồn: https://arxiv.org/abs/2612.48479 · 📅 2026-12-31T00:00:00.000Z

👍 23 (Hugging Face Daily Papers) · code: https://github.com/cosmosjhj/R-DiT — Diffusion models have primarily scaled along two axes: increasing the number of model estimations and increasing the capacity of the denoiser. The former exhibits diminishing returns as sampling depth grows, while the latter improves generation at the cost of increasingly large parameter and memory footprints. We introduce Recursive Diffusion Transformer (R-DiT), which introduces recursion depth as an additional compute-scaling axis. R-DiT repeatedly refines its hidden representation through shared Transformer blocks, increasing within-step computational depth without a proportional increase in the number of unique parameters. To make shared computation effective, we introduce recursion modulation, which conditions the denoiser jointly on diffusion time and recursion time. We further propose time-adaptive recursion, allocating different amounts of recursive computation across the denoising trajectory under a fixed compute budget. Remarkably, R-DiT achieves FIDs of 2.25 and 1.65 with only one and three Transformer blocks, respectively, on ImageNet 256times256. For text-to-image generation, scaling recursion within a single multimodal Transformer block improves GenEval from 13.46 to 81.12. Across image, language, and molecular diffusion, R-DiT consistently improves the quality-compute-parameter trade-off.
