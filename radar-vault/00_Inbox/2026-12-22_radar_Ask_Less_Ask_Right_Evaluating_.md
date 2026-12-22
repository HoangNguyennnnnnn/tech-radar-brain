---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30413
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Ask Less, Ask Right: Evaluating Multi-Turn History Taking in Single- and Multi-Specialty Clinical LLM Agents

> Nguồn: https://arxiv.org/abs/2612.30413 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30413v1 Announce Type: new 
Abstract: LLM doctors are increasingly popular due to their accessibility, speed and low cost. However, most benchmarks evaluating them are exam-style MCQs - where the full case history is available ab initio and 4 options are provided. Whereas, in the real clinics, patients arrive with an initial complaint, and clinicians ask questions to uncover key case information to make a diagnosis i.e. a multi-turn conversation. Several works examine the drop in performance from exam-style benchmarks to realistic multi-turn settings without 4 answer choices (i.e. free text evaluation). Recently, Multi-agent clinical LLM frameworks, which mimic a hospital -- with various agents specializing in different fields of medicine -- have emerged as the new standard for LLM medical diagnosis. However, Multi-agent frameworks have only been evaluated on exam-style benchmarks. Remedying this, we measure the deterioration of single and multi-agents when switching from these benchmarks to the realistic multi-turn free text setup across $1{,}389$ cases ($1{,}269$ MedQA and $120$ NEJM). Importantly, both frameworks are given the same limit on the number of questions they can ask. On MedQA, single-agent frameworks drop from $85.0\%$ to $39.8\%$, multi-agents drop from $84.6\%$ to $46.4\%$. This reduction in deterioration is backed by the higher fraction of patient facts uncovered through conversations. While the gap has reduced in multi-agent frameworks, it is still significant. To this end, we propose techniques including better architectures (the hub) and applying post-training techniques through GRPO-RLVR (left for future work) to improve the doctor's question asking abilities.
