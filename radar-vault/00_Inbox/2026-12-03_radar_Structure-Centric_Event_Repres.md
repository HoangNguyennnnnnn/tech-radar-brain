---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03261
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Structure-Centric Event Representation for Event-Mask-Annotation-Free Instance Segmentation

> Nguồn: https://arxiv.org/abs/2612.03261 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03261v1 Announce Type: new 
Abstract: The sparse and asynchronous nature of event streams makes dense annotation difficult, leading to a persistent shortage of labeled data for supervised event segmentation. Event-Mask-Annotation-Free (EMAF) learning offers a promising alternative, yet existing methods either reconstruct pseudo-images or transfer knowledge directly to event voxels. The former often introduces artifacts and suppresses high-frequency structures, while the latter suffers from representation mismatch with pretrained image models. To address this bottleneck, we propose a representation-oriented transfer framework for EMAF event segmentation. Instead of recovering dense appearance, we learn a contour-dominant event structural map supervised by RGB high-frequency cues during distillation. This representation preserves sparse event contours, avoids reconstruction-induced hallucination and information loss, and better matches the structural priors of the Segment Anything Model (SAM). To further improve cross-modal compatibility, we introduce spatial prior adaptation and sparse token alignment within the distillation pipeline. Extensive experiments show that our method consistently outperforms reconstruction-based and voxel-based transfer paradigms while maintaining competitive parameter efficiency.
