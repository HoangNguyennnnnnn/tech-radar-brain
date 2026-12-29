---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.44439
published: "2026-12-29T00:00:00.000Z"
signal: hf 8
---

# Crumble: Large-Scale Pretraining for Human-Object Interaction Reconstruction

> Nguồn: https://arxiv.org/abs/2612.44439 · 📅 2026-12-29T00:00:00.000Z

👍 8 (Hugging Face Daily Papers) · code: https://github.com/alex-bene/crumble — Images of people interacting with objects are abundant, yet their 3D annotations are scarce and mostly limited to lab captures. Existing approaches to 3D human-object interaction reconstruction either train on these constrained datasets and fail to generalize, or rely on foundation models for initialization followed by typically costly per-image optimization. Our key idea is to trade clean labels and test-time optimization for large-scale noisy supervision. We automatically annotate 1.45M diverse in-the-wild interactions with off-the-shelf foundation models that reconstruct humans and objects independently, and align them through monocular depth estimates. Individually, these labels can be noisy; at scale, they enable training our model "Crumble", which jointly predicts whole-body human and object poses, along with an interaction distance field, from a single image. On the challenging Open3DHOI in-the-wild benchmark, it outperforms all optimization-based and initialization-free learning-based methods without any initialization or test-time optimization. We also show successful transfer results on the standard in-lab BEHAVE benchmark. Beyond reconstruction, probing Crumble's frozen features sets a new state of the art for dense 3D human contact estimation on the DAMON and 3DIR benchmarks, surpassing all specialized methods. Our data, code, and models will be publicly released on the project page: https://crumble.abenetatos.com.
