---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.47616
published: "2026-12-31T00:00:00.000Z"
signal: hf 19
---

# Learning Motion Correspondence for Generative Line-Art Inbetweening

> Nguồn: https://arxiv.org/abs/2612.47616 · 📅 2026-12-31T00:00:00.000Z

👍 19 (Hugging Face Daily Papers) · code: https://github.com/YinHan-Zhang/SketchIn-between — Generating intermediate frames from keyframes can reduce the manual workload of hand-drawn animation, but it requires preserving clean lines during the transition to support downstream applications. Sparse line structures make reliable endpoint correspondence challenging, and even correctly matched endpoints leave the motion trajectories. We present SketchInbetween, a generative line-art inbetweening framework that uses the video synthesis objective to train its sparse point trajectory predictor, helping preserve fine strokes and contour continuity across intermediate frames. An endpoint-constrained trajectory predictor separates point matching from trajectory shape, using aligned shape supervision and a shared latent variable to produce multiple plausible motions. To reduce the cost of dense spatiotemporal attention while retaining interactions between corresponding regions across frames, we introduce motion sparse attention, which uses the same trajectories to prioritize motion-linked block pairs within a fixed attention budget. On our synthetic benchmark, SketchInbetween reduces Chamfer Distance by 61% relative to the next-best method and achieves the highest camera consistency. It also reduces attention calculation by 50% without lowering the quality on the ML240 benchmark.
