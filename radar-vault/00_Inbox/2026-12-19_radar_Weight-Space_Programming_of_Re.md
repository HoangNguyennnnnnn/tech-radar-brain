---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28354
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Weight-Space Programming of Reusable Neural Representations for Human Activity Recognition

> Nguồn: https://arxiv.org/abs/2612.28354 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28354v1 Announce Type: new 
Abstract: Self-supervised learning and sensor foundation models mitigate label scarcity in sensor-based Human Activity Recognition (HAR) by learning representations from unlabeled sensor datasets. Recently, Weight-Space Programming (WSP) emerged as an alternative to construct neural networks by translating domain knowledge into numerical weights through a large language model (LLM).
In this paper, we investigate whether LLMs can program neural HAR encoders using domain knowledge about inertial sensing and movement. We conduct an investigation across seven neural architectures, six wearable HAR datasets, and five labeled training budgets, evaluating linear probing, nonlinear probing with frozen encoders, and end-to-end fine-tuning. We compare with random initialization, LLM-assisted handcrafted features, self-supervised encoders, and sensor foundation models. With the full validation partition, six of seven programmed encoders outperform matched random initialization under nonlinear probing on each dataset. In an exploratory case study of iSPLInception, with ten labeled training windows per class, WSP improves nonlinear-probe macro-F1 by 26.89 percentage points over random initialization and by 4.21 points over architecture-matched self-supervised pre-training. The programmed encoder also provides an advantageous initialization for fine-tuning under limited labeled training data, despite exhibiting weaker linear accessibility than its self-supervised counterpart. Controlled weight permutation experiments show that the downstream utility of the evaluated programmed encoders depends on the organization of their numerical parameters. These findings demonstrate the feasibility of constructing reusable neural representations without sensor-data pre-training.
