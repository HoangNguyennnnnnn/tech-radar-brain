---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31972
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# TIVI: Internalizing Visual Inspection through Tool-Guided Exploration for AI-Generated Image Detection

> Nguồn: https://arxiv.org/abs/2612.31972 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31972v1 Announce Type: new 
Abstract: As AI-generated images become increasingly realistic, reliable detection is becoming more challenging. Existing detectors often rely on generator-specific artifacts, limiting their generalization to unseen generators. Vision-language models (VLMs) offer broader visual-semantic understanding but can overlook subtle anomalies, while tool-augmented methods incur additional inference-time costs. We propose TIVI (Tool-guided Internalization of Visual Inspection), a framework that uses tool observations only during training to strengthen a VLM's ability to detect and interpret subtle visual cues independently. TIVI probes which tools help correct base-model errors and rewards training trajectories that invoke the identified tools and yield correct predictions. On difficult images where direct predictions repeatedly fail, these trajectories reveal details the model overlooks and guide it toward closer inspection and more accurate interpretation of visual evidence. TIVI jointly trains direct and tool-assisted responses under a shared policy through dual-path GRPO while gradually decaying tool-specific incentives, encouraging the model to apply learned inspection abilities to direct judgments. Across seven benchmarks, TIVI raises Qwen3.5-4B's averaged detection accuracy from 76.43% to 84.60%, compared with 77.7% for the GRPO baseline. Without tool calls, the trained model also corrects some errors that none of the six tools helped the base model resolve. These results highlight the potential of VLMs for generalizable AI-generated image detection.
