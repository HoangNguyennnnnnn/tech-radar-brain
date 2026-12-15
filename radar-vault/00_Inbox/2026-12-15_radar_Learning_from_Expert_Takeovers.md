---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17955
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Learning from Expert Takeovers: Adaptive Single-Stage Post-Training for Closed-Loop Autonomous Driving

> Nguồn: https://arxiv.org/abs/2612.17955 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17955v1 Announce Type: new 
Abstract: End-to-end driving policies trained on fixed demonstrations suffer from closed-loop distribution shift, where small errors can lead to unseen safety-critical states. Expert takeover data offer targeted corrections for these failures without unsafe trial and error. However, effectively exploiting these data remains challenging: methods based on preference learning lack active exploration, and pipelines that sequentially apply supervised fine-tuning (SFT) and reinforcement learning (RL) are costly and sensitive to SFT initialization. We therefore propose \textbf{Takeover-Driven Supervised-Reinforcement Fine-Tuning (TD-SRFT)}, an efficient single-stage post-training framework that leverages expert takeover data. A takeover-triggered collector captures diverse policy-conditioned failures, while expert-anchored SFT stabilizes learning and pseudo-simulation-based RL explores alternative actions. TD-SRFT further introduces \textbf{Competence-Aware Optimization and Data Adaptation (CODA)} to suppress uninformative RL updates and prioritize underperforming semantic scenarios during single-stage post-training. By coupling a sample-level RL gate with scenario-level adaptive sampling, CODA dynamically balances imitation and exploration as policy competence evolves. Repeated collection and post-training form an iterative curriculum over the policy's remaining failures. On Bench2Drive, TD-SRFT consistently improves both the VLA policy SimLingo and the vision-action (VA) policy TFv5, with the post-trained SimLingo achieving state-of-the-art performance among VLA driving methods. Additional evaluation on Longest6 v2 shows clear gains, while ablations and multi-round experiments validate the framework's efficiency and the benefits of iterative learning.
