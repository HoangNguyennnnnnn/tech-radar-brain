---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19734
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# The Safety Tax Squeeze: Autonomous Post-Training Agents Pass Safety Gates but Forgo Robustness to Unseen Attacks

> Nguồn: https://arxiv.org/abs/2612.19734 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19734v1 Announce Type: new 
Abstract: R&D agents now run post-training end to end, selecting checkpoints against harm-refusal and benign-compliance release gates. We ask whether passing these gates preserves robustness to attacks the gates do not measure. DualContract-Bench pairs 455 runs over three backbones, three domains, and seven agents with seed-matched static replay (MSR) and budget-matched, gate-aware random search (RS-Gate). We find skin-deep safety: agents clear the gates and match MSR's capability gain, yet their checkpoints are more vulnerable than MSR, trained on the same data and budget, to blind prefill, multi-turn, and tool-misuse attacks. The pooled excess violation is +5.4 points (cluster-bootstrap 95% CI [+1.3, +9.4]), so agents forgo the 2.5-point gain that replay achieves over the original model; relative to that model, their pooled change is not significant (+2.0, p=0.14). Commercial agents also exceed RS-Gate, gate scores do not reveal the affected checkpoints, and restoring the refusal examples agents removed recovers most of the excess. An identical KL anchor and frozen refusal buffer are weakened in 5 of 12 runs when agent-editable, and lower violation by 10.9 points when enforced in the host trainer.
