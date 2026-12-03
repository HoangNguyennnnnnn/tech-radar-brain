---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03061
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# GRACE: Generalizable Reconstruction Across Cameras and Environments

> Nguồn: https://arxiv.org/abs/2612.03061 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03061v1 Announce Type: new 
Abstract: Pinhole feed-forward reconstruction models have demonstrated strong generalization under favorable geometric observability conditions, but limited viewing coverage of complex environments often degrades performance. Wide-field-of-view cameras can help with broader observations, but extending pinhole models to these cameras across environments requires preserving reliable camera geometry. We identify three challenges: coupled errors in camera and scene geometry, shifts in geometric observability, and insufficient coverage of training camera configurations. We thus introduce GRACE, which enables reconstruction across cameras and environments through control of camera and training geometry. To make reconstruction follow the specified camera, GRACE injects ray embeddings before the decoder to guide scene geometry and uses the same rays to construct local point maps. During training, observability-aware sampling explicitly controls geometric conditions, reducing camera-specific undersampling of certain geometric patterns. Finally, covisibility-preserving cross-camera augmentation expands FoV coverage while retaining geometric solvability. Experiments demonstrate GRACE's advantages on multi-camera benchmarks and extremely challenging real-world data.
