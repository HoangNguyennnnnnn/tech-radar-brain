---
type: rss-capture
created: 2026-12-20
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/openai-etched-inference-kernel-28-hours/
published: "Sat, 19 Dec 2026 04:00:56 +0000"
---

# OpenAI says models wrote Etched inference kernel in 28 hours

> Nguồn: https://www.aiaffairs.com/technology/openai-etched-inference-kernel-28-hours/ · 📅 Sat, 19 Dec 2026 04:00:56 +0000

OpenAI said on 18 December 2026 that its models wrote inference software for an Etched chip architecture absent from their training. A Kimi-K3 kernel reached 97% of its estimated performance ceiling in 28 hours. The work with Etched tested whether models could write software for unfamiliar chips. 
Key points 
OpenAI says its models built the kernel using documentation for Etched’s architecture and programming model. 
OpenAI says the kernel reached 97% of its estimated performance ceiling in 28 hours. 
OpenAI puts the kernel’s cosine similarity score above 0.999. 

OpenAI’s Kimi-K3 kernel reaches 97% of estimated ceiling 
Using documentation for Etched’s architecture and programming model, the models wrote a Gated MLA kernel, low-level code for part of Kimi-K3 inference. OpenAI compared it with a roofline , an estimate of the workload’s performance ceiling based on the chip’s computing capacity and memory bandwidth. OpenAI says the optimised kernel reached 97% of that estimate and scored above 0.999 on cosine similarity, which measures how closely two sets of numbers align. 
Crypto Briefing reported that Moonshot AI released the 2.8-trillion-parameter Kimi-K3 in July 2026. 
DeepSeek-V3.1 decode gains grow with concurrent requests 
OpenAI also tested its models on a Kimi-K3 implementation already optimised by engineers and AI agents. After another 30 hours, prefill throughput per chip rose 14%, OpenAI says. The revised version scored above 0.999 on cosine similarity against the original. Prefill processes the input before decode generates the output. 
For DeepSeek-V3.1 671B, OpenAI reports decode gains of 27% with one concurrent request, 49% with 16 and 116% with 256. Concurrency means requests handled at once.
