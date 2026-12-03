---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03359
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# RLEF: Reinforcement Learning from Ecosystem Feedback for LLM-Powered Industrial Retrieval

> Nguồn: https://arxiv.org/abs/2612.03359 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03359v1 Announce Type: new 
Abstract: Industrial recommendation systems increasingly use LLM-generated content as input, but the generators are still trained primarily with language-level objectives that ignore the retrieval outcomes their content induces. Attributed conversions appear to provide the missing supervision, but each conversion reflects a specific interaction. The resulting signal is sparse and does not generalize across the broader candidate set. We propose Reinforcement Learning from Ecosystem Feedback (RLEF), which combines attributed conversions with qualified off-loop engagement and turns them into a rank-based reward over the serving candidate index. For mobile app advertising on a major platform, we post-train an LLM generator with on-policy rollouts scored by the frozen production encoder and serving-time candidate index, rewarding profiles that rank feedback targets ahead of hard-negative competitors. Across five independent offline runs, RLEF improves recall@200 by 10.6% over a strong reward-filtered distillation baseline. Reward-source controls show that ecosystem feedback supplies most of the gain, while evaluations with nine dense encoders show transfer beyond the training embedding space. We deployed in two stages. A first launch introduced the semantic-profile path with a zero-shot generator and lifted the App Ads topline metric by 2.1% and conversion rate by 1.0%. A follow-up launch of the RLEF-trained generator, with an updated candidate ordering, added a further 2.79% and 0.8%, respectively.
