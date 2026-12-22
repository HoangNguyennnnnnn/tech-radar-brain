---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29622
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# SAM-FoundationX: An Open-Source, End-to-End Perception Pipeline for Millimetre-Accurate Zero-Shot 6-DoF Pose Estimation

> Nguồn: https://arxiv.org/abs/2612.29622 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29622v1 Announce Type: new 
Abstract: Robotic manipulation requires accurate object localization in workcells whose part catalogues, camera configurations, and visual conditions can change. We present SAM-FoundationX, an open-source perception pipeline for CAD-based 6-DoF object pose estimation that combines pretrained segmentation, stereo, and pose models without target-object neural-network fine-tuning. SAM 3 generates text-prompted instance proposals, and FoundationPose registers each candidate against its object model. For calibrated multi-view RGB input, FoundationStereo provides metric depth through feasibility-aware stereo-pair selection; measured depth can be used when available. Geometric feedback connects these stages through optional CAD-guided re-segmentation, render-based candidate ranking, and cross-view pose consolidation. Dataset-specific configurations expose the sensing and selection choices needed for deployment while keeping the pretrained networks fixed. We evaluate the pipeline on selected BOP datasets, covering household-object manipulation and industrial part localization. We then demonstrate the pipeline on a real AgileX Piper arm in a camera-calibration and pick-and-place workflow. The study examines how component integration, calibration, and proposal selection influence application-relevant perception, and discusses the requirements for connecting the resulting poses to a robotic manipulation system.
