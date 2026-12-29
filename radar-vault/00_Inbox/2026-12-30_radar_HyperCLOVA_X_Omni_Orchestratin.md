---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.43893
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# HyperCLOVA X Omni: Orchestrating Helpful and Reliable Agents for Real-World Services

> Nguồn: https://arxiv.org/abs/2612.43893 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.43893v1 Announce Type: new 
Abstract: We present HyperCLOVA X Omni, a multimodal model built to work as an agent on real services. It takes text, images, video, and audio and responds with text and tool calls, and it is designed to be useful, affordable, and controllable. On K-OnlineWebArena, our internal benchmark of 692 tasks on 24 live Korean websites, it completes 88.3% from screenshots alone, within 3.9 points of the best commercial API model we compare. Its mixture-of-experts language model and its use of the screen instead of the page text keep one task at 0.46 US cents at the GPU rental price, the lowest of six models and about one twentieth of the best model's cost. Against open models of a similar class, it scores highest on seven of eight Korean vision-language, three of four Korean text, and six of ten tool-use benchmarks. An agent on services that other people share must also keep to the line its operator sets. Our companion benchmark shows that a policy in the prompt is not enough for any of ten models, so we build this control into the model and its harness together. The same harness lets it work as the head of a team that splits a task, directs workers on one or more levels, and merges their reports, from long-video summarization to multi-drone search. A compact model, HyperCLOVA X Omni Edge, works under it and leads small open models on spatial and embodied perception; its variant HyperCLOVA X Omni Decisions returns a decision without writing text. Building it also taught us what scores do not show: the ability to use examples in context has to be trained, long inputs are better searched than read, and once a model can ground, grounding benchmarks stop telling how well it completes tasks. Our training optimizations are contributed upstream to open-source code, and ten of the benchmarks are from our group. HyperCLOVA X Omni will be available in NAVER services and across the businesses of NAVER CLOUD.
