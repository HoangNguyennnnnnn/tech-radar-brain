---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.45903
published: "Wed, 30 Dec 2026 00:00:00 -0500"
---

# Realtime-Venus-Omni-1.5: Faster Responses, Enhanced Streaming Understanding, and Native Tool Use in Full-Duplex Interaction

> Nguồn: https://arxiv.org/abs/2612.45903 · 📅 Wed, 30 Dec 2026 00:00:00 -0500

arXiv:2612.45903v1 Announce Type: new 
Abstract: Full-duplex multimodal models allow users and assistants to speak and listen concurrently. Our previous model, Realtime-Venus-Omni, could sustain a conversation during task execution, yet its performance was limited by interaction latency and gaps in streaming audiovisual understanding. Interaction latency arose from one-second input chunks, natural-language delegation of every tool request to the backend, and delays between video frame arrival and sampling. Streaming audiovisual understanding remained challenging when recalling earlier sounds, timing alerts, or distinguishing acknowledgments from interruptions. Realtime-Venus-Omni-1.5 is a 9B model that retains the dual-loop architecture of Realtime-Venus-Omni. We shorten input chunks from 1 s to 500 ms and synchronize speech synthesis with turn-taking decisions. Native tool calling lets the frontend invoke available tools without an extra round of backend inference. At the system level, OmniBus optimizes transport to ensure timely delivery of audiovisual inputs, further reducing interaction latency. A unified data pipeline covers offline, streaming, and proactive QA, full-duplex dialogue, and asynchronous task delegation. Duplex State Transition Learning (Duplex-STL) teaches when to speak, continue, or yield. OmniStream Memory extends vision-driven memory by retaining audio and visual tokens independently. On Full-Duplex-Bench v1, Realtime-Venus-Omni-1.5 reduces mean turn-taking latency from 1.87 to 0.82 s relative to its predecessor. On Full-Duplex-Bench v3, it ranks first among evaluated open-source models with 69.0% Pass@1 for tool use with streaming speech. Realtime-Venus-Omni-1.5 outperforms Qwen3-Omni on seven of eight video understanding benchmarks and GPT-Realtime-2 on all five online video interaction benchmarks.
