---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.48314
published: "2027-01-01T00:00:00.000Z"
signal: hf 9
---

# Compiling Omni-Modality via Unified Programmatic Representation

> Nguồn: https://arxiv.org/abs/2612.48314 · 📅 2027-01-01T00:00:00.000Z

👍 9 (Hugging Face Daily Papers) · code: https://github.com/Omni-Galaxies/UniPR — Multimodal large language models are moving toward omni-modality, where a system comprehends and generates content across arbitrary combinations of modalities. This requires understanding and generation to work in synergy, so that content inferred from the inputs carries over into every output. However, unified models leave the two semantically misaligned, while agentic systems connect them through prompts whose unspecified details are sampled from each generator's learned distribution. To fill the gap, we introduce UniPR, a Unified Programmatic Representation that expresses omni-modal content as one executable program shared by understanding and generation. Its declarative layer specifies facts, entities, relations and timed events, which its realization layer renders in each modality through code. We build a training-free system that decompiles inputs into the program, compiles it into omni-modal outputs and revises it across turns with one pretrained multimodal model. Experiments show that UniPR matches systems with dedicated generative models in semantic quality, achieves stronger synergy than existing unified models and preserves content across modalities, turns, inputs and time. Overall, executable programs serve as a unified representation for omni-modality and make multimodal generation transparent, controllable and editable. The project website is https://Omni-Galaxies.github.io/UniPR
