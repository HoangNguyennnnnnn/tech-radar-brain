---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17806
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Sim-to-Real Policy Repair using Weight-Space Programming

> Nguồn: https://arxiv.org/abs/2612.17806 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17806v1 Announce Type: new 
Abstract: Sim-to-real transfer remains a critical challenge in reinforcement learning for robotics. When policies that perform reliably in simulation fail in the real world, practitioners typically must retrain with modified simulator physics or finetune directly on the robot. Both paths demand heavy engineering effort, and real-world finetuning is often impractical or unsafe. Our hypothesis is that these deployment failures are not random: the sim-to-real gap systematically alters policy observations and action effects, causing the network to fail in structured, localized ways. Given only a small set of logged training and deployment rollouts, we prompt Large Language Models (LLMs) to infer what changed and repair the policy by directly editing its weights without gradient updates, a paradigm known as Weight-Space Programming (WSP). Beyond restoring task success, the resulting edits localize which policy weights and input-output pathways broke under the dynamics shift, offering an interpretable tool for debugging deployed policies. LLM-edited policies outperform finetuned policies under the same rollout budget across all 16 simulated manipulation shift settings and increase real-world task success on a Boston Dynamics Spot by up to 79%.
