---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31934
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Identify Then Generate: Curriculum Reinforcement Learning with Preference Utility Gain for Personalized Text Generation

> Nguồn: https://arxiv.org/abs/2612.31934 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31934v1 Announce Type: new 
Abstract: Personalized text generation requires large language models (LLMs) to produce responses that reflect individual users' preferences, which are typically inferred from their historical interactions. Prevailing approaches retrieve records that are semantically relevant to the query and condition generation on them, implicitly assuming that relevance implies usefulness. However, our empirical analysis reveals that this assumption often does not hold: records that closely match the query may contribute little to, or even degrade, the generated response, while less similar ones can be highly informative. Moreover, usefulness is not additive, as records that are individually helpful may become redundant or even conflicting when combined. These phenomena highlight the need to learn preference identification from generation quality, rather than delegating it to similarity matching. To this end, we propose Identify-Then-Generate (ITG), a curriculum reinforcement learning framework that teaches the LLM itself to identify useful preferences before generating. ITG organizes user history into coherent preference units and introduces Preference Utility Gain, which measures how much a combination of units moves the response toward what the user expects. Guided by this signal, ITG first learns to identify useful preferences and then learns to generate conditioned on them. Extensive experiments on the LaMP benchmark show that ITG consistently achieves state-of-the-art performance across diverse personalization tasks.
