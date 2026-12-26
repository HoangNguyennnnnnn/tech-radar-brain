---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/nvidia-engineer-rejects-open-iov-kernel-proposal-citing-llm-word-salad?utm_source=rss
published: "Sat, 26 Dec 2026 12:15:00 GMT"
---

# Nvidia engineer rejects Open-IOV kernel proposal, citing "LLM word salad"

> Nguồn: https://digestai.news/story/nvidia-engineer-rejects-open-iov-kernel-proposal-citing-llm-word-salad?utm_source=rss · 📅 Sat, 26 Dec 2026 12:15:00 GMT

Nvidia engineers rejected the Open-IOV driver for the Linux kernel, calling the proposal "nonsensical LLM word salad" and a "dumpster fire." 
Open-IOV allows GeForce users to share GPUs across virtual machines for free by faking the GPU System Processor, bypassing paid enterprise licensing. 
Nvidia maintains that its official Nova driver is the correct path for GPU support, while Open-IOV remains available as an independent, third-party project. 
Alexandre Courbot, an Nvidia engineer maintaining the Linux kernel's Nova driver, has rejected a proposal to include Arthur Rasmusson’s Open-IOV driver in the kernel. Open-IOV allows multiple virtual machines to share a single GeForce GPU without a paid enterprise license by faking the GPU System Processor (GSP). Courbot dismissed Rasmusson’s proposal as "nonsensical LLM word salad," while Nvidia colleague John Hubbard labeled the project an "AI-powered hobby" and a "dumpster fire." The rejection is supported by Danilo Krummrich of Red Hat, who stated that Nova is the designated path for GPU support and that there is no room for duplicate efforts. Courbot argues that faking GSP interfaces belongs in user space rather than the kernel, citing the difficulty of maintaining proprietary firmware interfaces. Rasmusson disputes the claims, noting that Nvidia publishes the relevant GSP structures. Meanwhile, an alternative project called Caraxes, developed by Silas Müller, also fakes the GSP but operates in user space. Open-IOV remains available for download independently, with version 1.0.9 released on Dec. 23. 
Sources: Tom's Hardware
