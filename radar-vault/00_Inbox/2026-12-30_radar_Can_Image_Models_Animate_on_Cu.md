---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.44940
published: "2026-12-29T00:00:00.000Z"
signal: hf 13
---

# Can Image Models Animate on Cue? A Benchmark and Agentic Workflow for GIF Generation

> Nguồn: https://arxiv.org/abs/2612.44940 · 📅 2026-12-29T00:00:00.000Z

👍 13 (Hugging Face Daily Papers) · code: https://github.com/Met4physics/GIFGen — Image models can now animate: they draw the frames of a motion on one sprite sheet, which is cut into frames and played as a GIF. Existing benchmarks, however, score single images, a few key states of a process, or continuous video, not whether such frames form the requested animation. We introduce GIFGen-Bench, to our knowledge the first benchmark built specifically for GIF generation with image models. Its 205 cases start from a text prompt, a still image, or an existing GIF, and its 19 dimensions cover motion control and temporal quality, storyboard and frame structure, reference adherence and fidelity, and long sequences. We evaluate 16 image models and find that good frames do not ensure controlled motion: nine of the 11 proprietary models score above 80 on cross-frame consistency, but none exceeds 68.9 on loop continuity. Long sequences hurt motion more than consistency, and open-weight models lag most in planning and motion. We therefore propose GIFGen, an agentic workflow that plans the action of every frame, cuts the sheet at the detected joins between its cells, and reviews and repairs the resulting GIF, without modifying the image model. GIFGen raises the overall score of all ten models we apply it to, by 8.1 points on average and by 11.4 points for the open-weight ones.
