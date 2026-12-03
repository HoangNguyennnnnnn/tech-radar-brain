---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03067
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models

> Nguồn: https://arxiv.org/abs/2612.03067 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03067v1 Announce Type: new 
Abstract: Looped models scale computation by repeatedly applying shared weights across depths, but reward fine-tuning typically pays for every pass used at deployment. We investigate whether improving a deep computation requires learning from equally deep rollouts. We evaluate mainstream open-weight looped models, including Looped-DiT, Ouro, Dory, Huginn, SenseNova-Loop, and LoopVL, across image generation, language reasoning, and vision-language understanding. Under matched training-time budgets, shallow training outperforms full-depth training in almost all primary image and language comparisons and remains competitive across additional seeds and rewards. Training at shallow depths with informative reward signals can unlock improvements at greater recurrent depths through shared weights. The effective training depth depends on whether shallow outputs provide informative reward signals. At deployment, reusing the trained core across all passes outperforms every single-position substitution on both image backbones. These gains extend across deployment depths and generalize beyond the training reward. Shallow reward fine-tuning thus offers a plug-and-play approach to depth-scalable improvement, without architectural changes or additional training objectives.
