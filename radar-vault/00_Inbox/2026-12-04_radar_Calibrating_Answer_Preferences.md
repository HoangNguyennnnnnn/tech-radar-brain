---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03246
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Calibrating Answer Preferences with Evidence-Aware Rewardsin Video Retrieval-Augmented Generation

> Nguồn: https://arxiv.org/abs/2612.03246 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03246v1 Announce Type: new 
Abstract: Video retrieval-augmented generation (Video-RAG) enables multimodal large language models to answer questions about long videos using retrieved segments. Existing studies largely focus on retrieval. Yet generation remains challenging even when the ground-truth evidence is retrieved, as visually similar distractors from the same video inevitably come with it. In a controlled Video-RAG setup that always includes the evidence and varies only the number of distractors, single-pass accuracy declines as more chunks are retrieved, while sampling several responses often recovers the correct answer. The correct answer is thus often among the generator's candidates but is not the one it prefers. We propose ANCHOR, an evidence-grounded preference calibration framework that ranks the candidates sampled for the same input by outcome-level correctness and by their grounding in the annotated evidence, and reinforces the higher-ranked ones. On two backbones, ANCHOR consistently improves accuracy under distractors without extra inference cost, and its gains extend to an out-of-distribution benchmark and to agentic Video-RAG pipelines.
