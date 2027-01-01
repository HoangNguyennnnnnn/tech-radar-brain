---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.50494
published: "Fri, 01 Jan 2027 00:00:00 -0500"
---

# DuplexBridge: Enabling Full-Duplex GUI Interaction with Turn-Based Large Multimodal Models

> Nguồn: https://arxiv.org/abs/2612.50494 · 📅 Fri, 01 Jan 2027 00:00:00 -0500

arXiv:2612.50494v1 Announce Type: new 
Abstract: OpenAI's Skydive streams desktop video and speech to a proprietary GPT planner that required a costly subscription at launch. Open-source assistants can use cheaper third-party planners, but common turn-based APIs can stream replies without accepting new input during generation. We introduce DuplexBridge, an interaction layer that places a small, fine-tuned native full-duplex model between the client and the planning API. We decouple continuous observation from on-demand planning. The model watches for progress without repeatedly asking the planner whether to wait, and accepts corrections while the planner works. We derive supervision from visible results, tool feedback and contrasting instruction histories. We evaluate the interaction control layer offline on Workday-50 and end-to-end performance live in AnyDive across 92 tasks (DeepSeek V4.1 Flash). On Workday-50, the controller achieves 49/50 (98.0%) crossed edit revocations, 23/25 (92.0%) four-way authorization-and-rescheduling accuracy, and zero invalid outputs. Live in AnyDive, DuplexBridge achieves the highest completion rate (95.7%, 88/92) with zero erroneous deliveries, cuts matched-success planner calls by 91.5% vs. high-speed async polling (2,612 to 223) and 70.3% vs. AnyDive (752 to 223), and achieves the fastest median publish-to-delivery latency (1.87 s vs. 1.99 s async and 5.24 s AnyDive) with only 4.6% host-fallback calls.
