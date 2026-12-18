---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27925
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# TeleMatte: Synthesizing Video Matting Data for Background Replacement in Video Calls

> Nguồn: https://arxiv.org/abs/2612.27925 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27925v1 Announce Type: new 
Abstract: Every major teleconferencing platform offers real-time background replacement, yet these systems still fail in common situations -- they cut off objects that the speaker is holding, miss fingers during gestures, and treat people in the background as part of the call. These systems employ real-time, auxiliary-free video matting techniques that learn which objects belong to the foreground from their training data. However, existing datasets rarely contain a variety of scenarios that we often encounter in practice -- object interactions, pose variations, challenging lighting, and complex backgrounds. We argue that the drawbacks of existing video matting are a data problem rather than a modeling one, and present TeleMatte, a video matting dataset and generation pipeline for teleconferencing. TeleMatte generates videos from an attribute grid covering scene, lighting, subject appearance, framing, pose, as well as held and worn objects, labels them with SAM~3 and the guided matting model VideoMaMa, and checks each video and its matte with a hybrid human-VLM quality judge. Across six auxiliary-free models, RVM with ResNet and MobileNet, BiRefNet, VideoMaMa guided with automatic segmentation from GFM, SAM2-UNet and SAM3-UNet, when finetuned on TeleMatte reduces MAD by $60\%$ and MSE by $70\%$ on real-world captures with chroma-keyed ground truth.
