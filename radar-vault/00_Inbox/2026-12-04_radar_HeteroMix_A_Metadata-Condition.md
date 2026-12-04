---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03257
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# HeteroMix: A Metadata-Conditioned Mixture-of-Experts Foundation Model for Heterogeneous Earth Observation

> Nguồn: https://arxiv.org/abs/2612.03257 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03257v1 Announce Type: new 
Abstract: Earth observation (EO) data span multiple modalities and exhibit substantial heterogeneity in spatial resolution, spectral characteristics, and temporal coverage, making it challenging for existing foundation models to capture both shared cross-modal patterns and modality-specific characteristics. To address this challenge, this work introduces HeteroST-100M, a large-scale spatiotemporal pretraining dataset comprising approximately 100 million image patches. It integrates spatially aligned observations from eight distinct EO data sources across seven spatial resolution levels, ranging from 0.5 to 30 m, with diverse temporal sampling patterns and product types. Building on this dataset, HeteroMix is proposed as a metadata-conditioned mixture-of-experts framework that leverages physical observation descriptors to dynamically adapt tokenization and expert routing within a shared encoder. This design facilitates cross-modal knowledge sharing while preserving modality-specific characteristics. We pretrain HeteroMix with multimodal masked reconstruction, enabling its unified Transformer encoder to learn sensor-agnostic representations that generalize to both seen and unseen sensor configurations. Experiments on PANGAEA show that HeteroMix outperforms larger state-of-the-art models while requiring substantially fewer computational resources. The dataset, pre-trained model weights, and code are available at https://github.com/jinsun1999/HeteroMix.
