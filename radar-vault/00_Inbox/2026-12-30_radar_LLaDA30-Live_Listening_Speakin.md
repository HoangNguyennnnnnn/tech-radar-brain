---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.44721
published: "2026-12-29T00:00:00.000Z"
signal: hf 63
---

# LLaDA3.0-Live: Listening, Speaking, and Delegating in Real-Time Full Duplex

> Nguồn: https://arxiv.org/abs/2612.44721 · 📅 2026-12-29T00:00:00.000Z

👍 63 (Hugging Face Daily Papers) · code: https://github.com/inclusionAI/LLaDA3.0-Live — We introduce LLaDA3.0-Live, an open-source full-duplex speech-to-speech model integrating a streaming audio encoder, a 7.9B mixture-of-experts language backbone Thinker (1.3B active), and an expressive streaming audio decoder (Talker). Designed for real-time interaction, it aligns perception, generation, and delegation along a unified causal timeline to handle pauses, backchannels, and interruptions. For advanced delegation such as search and computer-use agents, it decouples dialogue from background execution and information integration. To reduce latency, Thinker jointly optimizes autoregressive and block diffusion objectives in a shared backbone for self-speculative decoding, while Talker achieves ~10~ms first-frame latency with fine-grained control over prosody, emotion, dialects, and paralinguistics. LLaDA3.0-Live scores 94.3 on the Artificial Analysis Intelligence Index Conversational Dynamics benchmark (600~ms interruption and 990~ms resumption latencies) and 53 on Full-Duplex-Bench v3, while surpassing GPT-Realtime-2 in streaming speech synthesis quality.
