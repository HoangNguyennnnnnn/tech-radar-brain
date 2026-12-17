---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23639
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# GAMES: Hierarchical Graph-Guided Agentic Modeling for Editable Scenes from Multi-View RGB Images

> Nguồn: https://arxiv.org/abs/2612.23639 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23639v1 Announce Type: new 
Abstract: Reconstructing interactive, editable scenes from multi-view RGB images requires accurate object geometry, appearance, and spatial relationships, together with individually manipulable objects. Existing methods often struggle to faithfully recover object shapes and layouts. We present GAMES, an agentic framework that turns spatial dependencies into an explicit reconstruction schedule. Specifically, GAMES combines predicted geometry with multi-view instance evidence to construct a hierarchical scene graph encoding support and attachment relations. We combine procedural modeling with image-to-3D generation to initialize the scene, accommodating both interactive structures and complex geometry. Guided by the hierarchy, the agent refines object geometry and layout against the original observations in parent-to-child order, with subsequent corrections informed by the updated scene context. Geometric corrections take the form of part-parameter edits for procedural assets and control-lattice deformations for generated meshes. The framework further recovers missed objects as independent assets, corrects contact gaps and interpenetration, and alternates material and lighting refinement. The resulting scenes closely match the observed geometry, layout, and appearance. On ScanNet++ and Replica, GAMES achieves lower Chamfer distance and higher F@5cm than all evaluated baselines, and leads on PSNR, SSIM, and LPIPS on held-out views.
