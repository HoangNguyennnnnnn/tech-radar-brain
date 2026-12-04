---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03587
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Exploratory Decoding: Navigating Continuous Behavioral Spaces for Diverse Open-Ended LLM Generation

> Nguồn: https://arxiv.org/abs/2612.03587 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03587v1 Announce Type: new 
Abstract: Large Language Models (LLMs) often generate homogeneous outputs for open-ended tasks, limiting their ability to support idea exploration. In this paper, we observe that simply increasing model scale fails to improve the diversity of LLM outputs, suggesting that creativity represents a distinct capability dimension beyond the traditional LLM scaling laws. Existing approaches either introduce unstructured randomness at the token level through high temperature or rely on discrete textual concept prompts sampled from the model itself, which fail to explore novel behaviors beyond the model's dominant generation modes. Therefore, we introduce Exploratory Decoding, a framework that improves diverse generation by exploring a continuous behavioral concept space rather than discrete prompt space. Our key idea is to distill the model's concept-conditioned behaviors into soft-prompt prototypes and synthesize novel behavioral directions through the corresponding vector space extrapolation. For proprietary models without access to soft prompts, we further introduce an in-context variant that transfers explored soft prompts through textual surrogates. To evaluate diverse open-ended generation in realistic scenarios, we construct three multilingual benchmarks covering product design, persona-based response generation, and advertising creation, together with a set of validity-aware evaluation protocols. Experiments across open-source and proprietary LLMs demonstrate that Exploratory Decoding consistently improves output diversity and utility, highlighting behavioral space exploration as a complementary paradigm to parameter scaling for open-ended intelligence.
