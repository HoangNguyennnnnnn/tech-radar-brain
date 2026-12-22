---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31771
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# CadenceKV: Efficient Long-Horizon Robotic World Modeling via Predictive KV Cache Offloading

> Nguồn: https://arxiv.org/abs/2612.31771 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31771v1 Announce Type: new 
Abstract: Robotic world models support planning by predicting how a scene will change as a robot acts. A longer attention window lets the model use earlier observations to keep its predictions consistent over time. It also requires a larger key-value (KV) cache. Offloading older KV states to host memory saves GPU memory, but fetching them only after each layer computes its attention query can stall generation. We introduce CadenceKV, a training-free framework for predictive KV offloading in autoregressive video diffusion. Its multi-timescale predictor uses attention scores from the preceding chunk to prefetch relevant history. Within the current chunk, it predicts each layer's query from an earlier activation and the target layer's own conditioning. Existing query-aware selectors can thus identify changes in demand before the target query is available. The model reuses the refined selection across denoising steps, giving a deadline-aware scheduler multiple opportunities to incorporate newly retrieved KV states without blocking generation. On 34 s MiniWorld rollouts from held-out DROID episodes, CadenceKV achieves a 1.90x speedup over long-window inference. In the final 17 s, it improves three-view PSNR against recorded observations by 0.28 dB over the short window. On RoboTwin 2.0, CadenceKV reduces LingBot-VA's peak GPU history KV memory by 64% with similar task success.
