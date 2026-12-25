---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.38184
published: "Thu, 24 Dec 2026 00:00:00 -0500"
---

# Spatially Grounded Affordance Conditioning for Instruction-Guided 6-DoF Grasping

> Nguồn: https://arxiv.org/abs/2612.38184 · 📅 Thu, 24 Dec 2026 00:00:00 -0500

arXiv:2612.38184v1 Announce Type: new 
Abstract: Instruction-guided 6-DoF grasping requires translating task-level intent into grasps that are geometrically feasible and functionally appropriate. A task instruction states what the user wants, but does not necessarily specify the functional interaction or object part that a grasp generator must realize. We study spatially grounded affordance conditioning, which resolves image-instruction evidence into a compact, action-resolvable condition before geometric realization. In a staged perception-to-grasping system, semantic correctness alone does not show that the condition is supported by task-relevant spatial evidence, transferring masks or dense visual features carries source-view coordinates into the 3D stage. Our framework derives affordance-part predictions from class-specific activation maps (CAMs) constrained by interaction-mask localization and consistency objectives, tying semantic selection to its supporting spatial evidence. Only the selected condition's coordinate-free identity is mapped to canonical affordance text and passed to the Affordance-Guided Pose Estimation Network (AGPENet). AGPENet re-grounds this condition on the target point cloud before conditional diffusion generates task-compatible 6-DoF grasps. Controlled experiments isolate spatial supervision, evidence-selector coupling, 3D re-grounding, and diffusion conditioning. Under the aligned 3DAP protocol, AGPENet improves mAcc from 59.26% to 68.66% over 3DAPNet and increases grasp coverage from 44.63% to 57.07%. Matched real-robot experiments on a UR3 across four manipulation tasks increase end-to-end success from 27.5% to 87.5%. These results support grounded condition formation and target-frame re-grounding as an effective semantic-to-geometric interface for instruction-guided grasping.
