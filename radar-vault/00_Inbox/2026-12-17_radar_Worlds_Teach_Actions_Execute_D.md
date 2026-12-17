---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23828
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Worlds Teach, Actions Execute: Decoupled World-to-Action Distillation for Robot Manipulation

> Nguồn: https://arxiv.org/abs/2612.23828 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23828v1 Announce Type: new 
Abstract: World action models improve robot control by learning to predict future scenes alongside robot actions. However, running a large video model during control is costly. Recent methods reduce or skip video generation, but still need to run the video backbone at deployment. We introduce DAWN (Decoupled Action from World kNowledge), which uses a world model only as a training-time teacher and deploys a standalone action model. However, the teacher's future-scene features encode both object and gripper motion and visual appearance, such as background textures. Direct feature matching can therefore divert the action model's capacity toward visual details irrelevant to control. We address this by introducing an auxiliary image-generation branch to model appearance. During training, this branch and the action model jointly reconstruct the teacher's future-scene features, encouraging the action model to focus on changes relevant to manipulation. After training, both the world model and the auxiliary branch are dropped; the action model predicts actions directly from current observations and language instructions. Experiments on LIBERO, LIBERO-Plus, RoboTwin 2.0, and six real-world tasks demonstrate competitive manipulation performance. In our RTX 4090 comparison, DAWN reduces the reported inference latency from 148.5 to 79.6 ms (a 46.4% reduction) in comparison to a variant that always runs the world model, while achieving similar benchmark success rates.
