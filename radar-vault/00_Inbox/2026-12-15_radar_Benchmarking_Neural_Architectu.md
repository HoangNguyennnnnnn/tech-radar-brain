---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17671
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Benchmarking Neural Architectures and Conditioning Strategies for Virtual Analog Modeling of Guitar Overdrive Pedals

> Nguồn: https://arxiv.org/abs/2612.17671 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17671v1 Announce Type: new 
Abstract: Virtual Analog (VA) modeling aims to digitally reproduce the behavior of analog audio devices. Among these, an interesting use case is provided by guitar pedals, in particular overdrive pedals. They represent a particularly challenging application because of the strong nonlinear dynamics and user-adjustable controls that characterize them. While neural networks have demonstrated promising results for black-box VA modeling, the growing number of proposed architectures and conditioning strategies has made fair comparison increasingly difficult due to the lack of homogeneous datasets, experimental protocols, and evaluation metrics. This article presents a comprehensive benchmark of neural architectures and Feature-wise Linear Modulation (FiLM) conditioning mechanisms for the parametric modeling of guitar overdrive pedals using the Parametric OverDrive Dataset (pOD-set), the largest publicly available dataset specifically designed for this task. We evaluate five representative neural architectures in combination with three conditioning methods over all devices in the dataset, for a total of 405 models trained and evaluated under a unified protocol, enabling a systematic comparison in terms of parametric modeling accuracy, parameter count, and estimated computational cost. Results show that time-varying FiLM improves convolutional models, achieving the best waveform-domain reconstruction when combined with a gated convolutional architecture, while a state-space model with standard FiLM yields the lowest spectral errors. The proposed benchmark establishes a reproducible reference for conditioned neural VA modeling and provides practical insights into the trade-offs between architectural design, conditioning strategy, reconstruction accuracy, and computational complexity, paving the way toward the development of increasingly effective neural VA models.
