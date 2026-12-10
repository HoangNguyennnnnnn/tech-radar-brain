---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14611
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# GeoHyper: A Geometry-Constrained Hypernetwork for Context-Conditioned LoRA Generation in Multimodal Jailbreak Defense

> Nguồn: https://arxiv.org/abs/2612.14611 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14611v1 Announce Type: new 
Abstract: Despite advances in safety alignment, Vision-Language Models (VLMs) frequently fail to generalize across structurally diverse and evasive attack scenarios. While recent defenses use independently derived safety-reference signals to guide inference-time decisions, they remain vulnerable to diverse jailbreaks. We first conduct an empirical study and discover that complex multimodal attack-context variations significantly weaken the safety-reference signals used for defense decisions, motivating safety interventions derived directly from the joint image--text context rather than from an isolated reference signal. To address this limitation, we propose GeoHyper, the first multimodal jailbreak defense framework that learns to generate an adaptive LoRA update for each request from its full image--text context. GeoHyper learns this mapping through representation-level refusal redirection and benign preservation, while constraining the generated updates to a safety-oriented subspace. Extensive experiments across five VLMs and diverse multimodal jailbreak attacks demonstrate that GeoHyper achieves superior jailbreak resistance over existing defenses, effectively mitigating the safety-utility trade-off and preserving the models' general capabilities.
