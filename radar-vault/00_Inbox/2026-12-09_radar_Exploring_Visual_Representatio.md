---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12528
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Exploring Visual Representations for World-Action Models

> Nguồn: https://arxiv.org/abs/2612.12528 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12528v1 Announce Type: new 
Abstract: In this paper, we study which visual representation a world-action model should use as its state, the space in which it predicts how a scene evolves and which actions to take. Specifically, we conduct a controlled study (VR4WAM) that varies only this space and trains more than 100 world-action models of the same architecture from scratch. We first compare single spaces, two reconstruction latents from video and image generators and four representation latents from pretrained encoders, and evaluate each in and out of domain: representation latents provide a better state, predominantly out of domain. We then study how to couple a representation latent with a second space, through aligning or input couplings: the second space helps when it serves as a training target rather than as an input, and as a target it lets the model attain the strengths of both spaces. These findings yield a simple yet effective recipe, a representation latent aligned to a second space by Feature Forcing. Pretrained on about 24,000 hours of robot data, the recipe outperforms models pretrained on either space alone and achieves state-of-the-art results on RoboTwin, RoboCasa, and, among memory-free policies, RoboDojo.
