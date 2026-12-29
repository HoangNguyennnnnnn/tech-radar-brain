---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.45296
published: "2026-12-29T00:00:00.000Z"
signal: hf 6
---

# OMNIVIA Technical Report

> Nguồn: https://arxiv.org/abs/2612.45296 · 📅 2026-12-29T00:00:00.000Z

👍 6 (Hugging Face Daily Papers) · code: https://github.com/ai-forever/russian-omni-duplex — We present OMNIVIA, the first open-source Russian omni-modal system for real-time full-duplex dialogue. The system is built on a tandem architecture combining an external language model, Thinker, with a 3B-parameter full-duplex speech model, Talker. While Thinker prepares a response, analyzes a video stream, or invokes external tools, Talker continues interacting with the user. Talker can simultaneously listen and speak, sustain the conversation with short backchannels, and react to interruptions with an 80 ms control step. This tandem architecture makes it possible to expand the assistant's intellectual capabilities without retraining the speech model. The system also supports voice cloning from an audio sample. To train Talker, we developed two large-scale data preparation pipelines: one for annotating natural dialogues and another for generating synthetic full-duplex dialogues with modeled backchannels and interruptions. To optimize dialogue dynamics, we developed a reinforcement learning method based on GRPO with frame-level reward assignment, which improves active listening accuracy and reduces interruption reaction time. INT8 quantization and streaming inference optimizations allow running Talker in real time on a single consumer RTX 3080 GPU with 10 GB of VRAM. On a Russian adaptation of Full-Duplex-Bench-v2, the system achieved an average score of 4.48 out of 5 per turn.
