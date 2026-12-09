---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.11771
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Decomposing Where IC3 Gets Stuck with LLM Agents for Hardware Model Checking

> Nguồn: https://arxiv.org/abs/2612.11771 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.11771v1 Announce Type: new 
Abstract: IC3 often gets stuck at one frame. We present CLAD (Checker Locates, Agent Decomposes), in which IC3 locates the proof gap where it gets stuck. An LLM agent infers the design semantics from the RTL code and decomposes this proof gap into auxiliary properties. These auxiliaries guide the search of IC3 so that it makes progress again. In our experiments, CLAD formally proves all 66 properties of two RISC-V processors that the IC3 engine of the state-of-the-art model checker rIC3 cannot prove within 5 hours. With proof reuse across properties, CLAD proves all 37 PicoRV32 properties with either GPT-6.1 Sol or DeepSeek-V4.1-Flash, taking 3.7 and 8.7 minutes per property on average, respectively.
