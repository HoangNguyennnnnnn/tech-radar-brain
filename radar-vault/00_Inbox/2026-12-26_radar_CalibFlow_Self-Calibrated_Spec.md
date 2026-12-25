---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.38977
published: "2026-12-25T00:00:00.000Z"
signal: hf 7
---

# CalibFlow: Self-Calibrated Spectral Flow for Training-Free Model Merging

> Nguồn: https://arxiv.org/abs/2612.38977 · 📅 2026-12-25T00:00:00.000Z

👍 7 (Hugging Face Daily Papers) · code: https://github.com/inclusionAI/Uni-merge — When specialist models share a pretrained checkpoint, their weights reveal what changed but rarely which inputs depend on each change. Naive parameter averaging and weight-only objectives struggle when specialist updates overlap across domains and vary widely in norm, while activation-only regressions risk amplifying drift along poorly sampled directions. CalibFlow combines a weight-based proxy with prompt activations to identify where to match each specialist through alignment-adaptive mixing, and can include the pretrained model (Base) as a zero-target boundary domain on unlabeled general prompts. Width-normalized finite-time spectral flow preserves Base on the joint kernel and bounds drift in weakly constrained directions, while a restarted second pass from the same update gives greater weight to specialists with larger relative pilot errors. Across four pretrained base models spanning two architecture families and merging settings ranging from 4 to 16 experts, CalibFlow outperforms competitive baselines in both general-capability retention and specialist absorption without task-specific hyperparameter retuning.
