---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.35524
published: "2026-12-25T00:00:00.000Z"
signal: hf 31
---

# Omni-Agent: Harnessing Agents for Any Modality

> Nguồn: https://arxiv.org/abs/2612.35524 · 📅 2026-12-25T00:00:00.000Z

👍 31 (Hugging Face Daily Papers) · code: https://github.com/Omni-Verses/Omni-Agent — The data that people and instruments produce extend far beyond text, images, audio and video: medical volumes, physiological and seismic signals, radar, 3D scans, and their combinations. Native omni-modal models ingest only 15 of the 126 modalities in the atlas we compile, and coding agents open almost any file yet often misread its content. We present Omni-Agent, an open-source agent harness that lets any LLM perceive, understand and reason over arbitrary modalities without training. It builds on one observation: modalities form an open set, whereas the data forms that carry them are closed. Its Sense layer attaches perception operators to eleven such forms; they verify on the bytes how a file is decoded and read its content from coarse to fine. Its Mind layer solves each question along independent trajectories and, wherever these disagree, measures the files again. We score perception and answers separately on ten backbones, three GPT models and seven open-weight models from 9B to 552B parameters. Over a tools-only agent, Omni-Agent improves perception on hard tasks by 10.1 points and overall answer accuracy by 8.8 points on average, with gains on every backbone. With GPT-6.2-sol it reaches 98.1% perception accuracy and surpasses Claude Code with Claude Opus 5 by 12.5 points on hard tasks.
