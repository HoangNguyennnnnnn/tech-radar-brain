---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23492
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# C-Looped-DiTs: Compressed Looped Diffusion Transformers for Efficient Text-to-Image Synthesis

> Nguồn: https://arxiv.org/abs/2612.23492 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23492v1 Announce Type: new 
Abstract: Looped Diffusion Transformers (Looped-DiTs) have shown considerable potential in text-to-image generation tasks. By iteratively applying the same transformer blocks in a recurrent manner, a looped diffusion transformer can generate higher-quality images than vanilla diffusion transformers by progressively refining its own internal representations before making a final prediction. Despite their strong performance, Looped-DiTs are inefficient, as each extra loop adds new compute overheads. To address this challenge, we propose Compressed Looped Diffusion Transformers (C-Looped-DiTs). Instead of looping all tokens directly, C-Looped-DiTs compress the image tokens before the loop operation and decompress them after the loop operation, greatly reducing the computational overhead of each additional loop. The compression modules employ an entropy-based region grouping policy that prioritizes compressing low-complexity regions that benefit little from extra looped refinement passes. Using Looped-DiT-B/16 as the base model, C-Looped-DiT-B/16 achieves comparable performance on text-to-image generation benchmarks such as GenEval, DPG and SpatialGenEval while reducing the total compute by 40% during sampling. These results establish C-Looped-DiT as an effective and efficient method for building image generation models.
