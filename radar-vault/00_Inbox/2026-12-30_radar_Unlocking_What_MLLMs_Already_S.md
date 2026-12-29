---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.42597
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# Unlocking What MLLMs Already See for Hallucination Mitigation

> Nguồn: https://arxiv.org/abs/2612.42597 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.42597v1 Announce Type: new 
Abstract: Hallucinations remain a critical challenge for Multimodal Large Language Models (MLLMs), which often generate statements inconsistent with the input image. In this work, we uncover a generation-verification gap: although an MLLM may hallucinate during generation, it can often recognize these hallucinations when its output is decomposed into atomic claims and each claim is independently verified against the image. Building on this observation, we propose a self-supervised framework called SVG-OPD (Self-Verification Guided On-Policy Distillation), which turns this self-verification capability into more reliable generation behavior. SVG-OPD first elicits complementary fact-oriented and probing responses, decomposes them into atomic claims, and self-verifies each claim to identify hallucinated and non-hallucinated content. These verified claims are then provided as privileged information to a frozen teacher, whose token-level distributions supervise student-generated trajectories through on-policy distillation. Unlike existing training methods, SVG-OPD requires neither external knowledge nor a stronger teacher model, instead exploiting the MLLM's own visual verification capability for hallucination-aware post-training. Extensive experiments across generative and discriminative hallucination benchmarks, model families, and scales show that SVG-OPD substantially mitigates hallucinations while broadly preserving general multimodal capabilities. Our code is available at https://github.com/fengjubo/svg-opd.
