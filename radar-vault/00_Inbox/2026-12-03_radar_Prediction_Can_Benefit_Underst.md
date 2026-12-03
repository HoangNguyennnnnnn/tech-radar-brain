---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02876
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Prediction Can Benefit Understanding: Visual Prediction as Complementary Supervision for Video LLMs

> Nguồn: https://arxiv.org/abs/2612.02876 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02876v1 Announce Type: new 
Abstract: Learning to predict visual content that is not observed is a powerful source of self-supervision, yielding strong video representations. Video large language models (video LLMs), however, are trained almost entirely with language supervision; in the standard recipe, the video serves only as input and is never itself predicted. Prior work has unified visual generation and understanding in single models, yet whether such a visual prediction objective benefits understanding has not been systematically reported. In this work, we systematically investigate how visual prediction and understanding interact within a video LLM, asking whether visual prediction improves understanding. During model training, we remove a segment from a video and train the model to predict the visual features of that segment from the rest of the video and a description of the segment. A counterpart trained on the same data with language supervision alone serves as the control. At all three scales, from 0.8B to 4B, learning to predict improves every video understanding and temporal grounding benchmark we evaluate, with gains at 0.8B and 2B of up to 3.3 points on MVBench, 3.3 points on TempCompass and 3.4 points in mean grounding mIoU. Controlled ablations at multiple levels confirm that the gain is robust across design choices and data sources, and an analysis of the trained models shows how prediction benefits understanding. These results show that visual prediction can serve as a general supervision paradigm for video LLMs, complementing language with a signal drawn from the video itself.
