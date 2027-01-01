---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.48799
published: "2026-12-31T00:00:00.000Z"
signal: hf 7
---

# CineLong: Consistent Long-Horizon Multi-Shot Audio-Visual Generation

> Nguồn: https://arxiv.org/abs/2612.48799 · 📅 2026-12-31T00:00:00.000Z

👍 7 (Hugging Face Daily Papers) · code: https://github.com/onevfall/CineLong — Generating coherent long-form audio-visual narratives requires preserving character and scene identities while maintaining the continuity of motion and sound across shots. This calls for training data annotations that connect local events across a narrative and a memory mechanism that retrieves useful context from an expanding, imperfect generation history. To this end, we construct CineLong-709K, a long-video dataset comprising 708,794 videos totaling approximately 20k hours, with individual sequences lasting up to 148 seconds. Its global-to-local annotations link persistent identities to local events, dialogue, and cross-chunk dependencies. Building on this dataset, we propose CineLong, a framework for long-horizon audio-visual generation that combines long-term memory for recalling characters, voices, and scenes with short-term memory for continuing ongoing actions and speech. At inference, a Goal-Driven Memory Agent (GDMA) uses the target prompt to select relevant historical chunks and the most useful keyframe within each of their shots, retaining the associated audio as context. To improve robustness, Audio-Visual Error Recycling (AVER) introduces model-derived visual and acoustic errors into memory during training. On CineLong-Bench, CineLong outperforms existing baselines in subject and background recall, cross-chunk audio continuity, and script adherence, while maintaining competitive visual quality.
