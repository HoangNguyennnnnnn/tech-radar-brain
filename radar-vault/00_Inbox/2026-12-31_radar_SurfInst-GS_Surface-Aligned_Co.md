---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.45777
published: "Wed, 30 Dec 2026 00:00:00 -0500"
---

# SurfInst-GS: Surface-Aligned Contrastive Instance Gaussian Splatting SLAM with Lightweight Semantic Purification and Multi-Plane Editing

> Nguồn: https://arxiv.org/abs/2612.45777 · 📅 Wed, 30 Dec 2026 00:00:00 -0500

arXiv:2612.45777v1 Announce Type: new 
Abstract: Real-time dense simultaneous localization and mapping (SLAM) with open-vocabulary 3D instance understanding and interactive editability remains challenging. Existing open-vocabulary 3D Gaussian Splatting (3DGS) systems either distill high-dimensional language features onto every Gaussian--causing severe memory overhead, cross-boundary feature bleed, and sub-2 FPS mapping--or rely on heavy multimodal large language models (MLLMs) offline. We present SurfInst-GS, a decoupled RGB-D 3DGS SLAM framework uniting surface-aligned instance mapping, lightweight semantic purification, and multi-plane editing. During online mapping at ~30 FPS, SurfInst-GS couples minimum-axis surface flatness regularization with a compact 12-d unit-sphere contrastive instance field and semantic-gradient Gaussian splitting, followed by a 0.33 s closed-form visibility lifting. Offline, in only 4.07 s without any MLLM, it purifies object semantics via Top-3 high-definition SigLIP2 cropping, dual-space Z-score fusion, affinity merging, and 3D connected-component bilateral CRF refinement. Finally, orthogonal 1-3 support-plane decomposition enables 2-3 s interactive multi-plane 3DGS inpainting. On Replica, SurfInst-GS achieves 37.37 dB PSNR, 0.3219 Global-102 mIoU, 55.13% single-query mAcc (#1 overall at ~30x faster mapping), and 96.57% hole alpha fill. Code is available at https://github.com/zhenzhongcao/SurfInst-GS.
