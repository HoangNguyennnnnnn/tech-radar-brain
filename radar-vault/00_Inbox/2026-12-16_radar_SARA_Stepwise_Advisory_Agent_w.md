---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19718
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# SARA: Stepwise Advisory Agent with Counterfactual Repair Augmentation

> Nguồn: https://arxiv.org/abs/2612.19718 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19718v1 Announce Type: new 
Abstract: We introduce SARA (Stepwise Advisory Agent with Counterfactual Repair Augmentation), a dual-agent framework where an advisory agent repairs a failed trajectory from the base agent. Given a failed trajectory, unlike existing work identifying a failed action, SARA identifies a failed hypothesis and experiments with a repaired hypothesis. Experiment with a counterfactual rollout is successful if task succeeds, and successful experiments are stored into memory. At inference time, an advisory agent retrieves these verified experiences and provides step-level verbal feedback, requiring neither model parameters nor additional rollouts during live execution. This structure allows online learning, which is critical for training from accumulating real-world user requests. Experiments on agentic coding (AppWorld) show that SARA consistently improves task performance, while its hypothesis-based reasoning framework also transfers to spatial decision making (ALFWorld).
