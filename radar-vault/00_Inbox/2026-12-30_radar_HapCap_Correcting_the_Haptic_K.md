---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.44630
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# HapCap: Correcting the Haptic Knowledge of a Vision-Language Model with a Few Human Haptic Attribute Ratings

> Nguồn: https://arxiv.org/abs/2612.44630 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.44630v1 Announce Type: new 
Abstract: For robots to handle everyday objects as people expect, they need to know how people rate properties of those objects such as hardness and roughness. Human haptic attribute estimation provides this knowledge by predicting human ratings on haptic adjectives from an object's image and haptic signals. However, prior estimators learn how objects feel only from one of the few small rating datasets; their knowledge therefore stays largely confined to that dataset. We present HapCap, a human haptic attribute estimator built on large-scale pretrained models. A frozen time-series foundation model encodes the haptic signals, and a Vision-Language Model (VLM) reads the result together with the object image. Instead of training from scratch, we adapt the VLM with Low-Rank Adaptation (LoRA) on a small number of human ratings, which corrects what the VLM already knows about the feel of objects. We evaluate HapCap on 52 everyday objects from PHAC-2, a public dataset in which a robot touched each object and multiple people rated it on a set of haptic adjectives. On all four metrics, HapCap agrees with these ratings more closely than prior estimators trained only on the rating dataset (e.g., a mean absolute error of 0.42 vs. 0.45 on a 1-5 scale) and performs comparably to the best of them with half the training data. Beyond the ratings, HapCap outputs the rationale for each estimate as text and can thus caption the haptic attributes of objects from the haptic data of robots. The code will be made publicly available upon acceptance.
