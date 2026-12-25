---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/developer-boots-macos-natively-on-non-apple-arm-systems-with-custom-me?utm_source=rss
published: "Thu, 24 Dec 2026 15:42:51 GMT"
---

# Developer boots macOS natively on non-Apple Arm systems with custom Metal driver

> Nguồn: https://digestai.news/story/developer-boots-macos-natively-on-non-apple-arm-systems-with-custom-me?utm_source=rss · 📅 Thu, 24 Dec 2026 15:42:51 GMT

macOS 27 booted bare-metal on a 128-core Ampere Altra Max workstation and a Raspberry Pi 5 
Custom Metal driver Windfall enables discrete AMD GPUs, outperforming base M4 chips in select LLM generation tasks 
Kernel modifications bypassed macOS limit of 64 CPU cores, enabling 126 active cores on Ampere hardware 
The project relies on open-source tools such as Pectin and Project Malum to run Apple's XNU kernel on bare-metal Arm systems without Apple Silicon. To enable graphics acceleration, the author developed a custom Arm Metal driver called Windfall, which provides support for discrete AMD GPUs across Polaris, RDNA2, and RDNA3 architectures. Benchmarks showed that an AMD RX 580 paired with a Raspberry Pi 5 surpassed a base M4 Mac mini in token generation speed for smaller LLMs like Llama 3.2 3B. The project required kernel modifications to bypass macOS's hardcoded 64-core ceiling, allowing 126 cores on the Thelio Astra to reach 1.5 Teraflops in FP64 HPL benchmarks. System limitations remain, including the absence of Apple features like SIP, Apple TV, Messages, and Apple Music, alongside UI rendering bugs. 
Sources: jeffgeerling.com
