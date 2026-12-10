---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14553
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Gaze-Aware VLMs for Object Grounding in Human-Robot Interaction

> Nguồn: https://arxiv.org/abs/2612.14553 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14553v1 Announce Type: new 
Abstract: In embodied human-robot interaction, people often refer to objects with underspecified language and behavioral cues such as gaze, for example saying "clean that" while looking at a vase. Vision-language models (VLMs) can read such behavior from images but cannot directly use the precise gaze direction a robot's sensors record. We study how to feed gaze directly into a VLM's input for object grounding, in three stages. Because the source interaction data contain no images, we first reconstruct the scenes in a virtual environment and render them from user, robot, and distributed viewpoints, and we train a gaze-alignment model that predicts when the user is attending to the target. Stage 1 then compares design choices in a fully crossed experiment: which camera view to use, whether to keep all frames or only the single predicted target-attended frame, and how to inject gaze (none, a visible marker on the frame, or patch-level feature weighting). Task-specific adaptation mattered most: the fine-tuned model outperformed both its untuned base and GPT-4o on target-related questions, and keeping the whole frame sequence beat using one frame. Gaze was not uniformly useful, since drawing it on every frame can hide the object and reduce accuracy on object type, color, and shape. Stage 2 therefore adopts a hybrid design that shows the gaze marker only on the predicted target-attended frame and leaves the rest of the clip untouched; it was the most balanced across question types, and no alternative significantly outperformed it. In Stage 3, a model adapted only on the virtual data improved on instructions collected in a real office, most clearly for relative position, which suggests that virtual reconstruction is a practical way to gather behavior-grounded interaction data.
