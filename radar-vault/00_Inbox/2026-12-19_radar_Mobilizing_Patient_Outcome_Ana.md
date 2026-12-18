---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27546
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Mobilizing Patient Outcome Analysis by Small Language Models

> Nguồn: https://arxiv.org/abs/2612.27546 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27546v1 Announce Type: new 
Abstract: Small language models (SLMs) offer a promising foundation for privacy-preserving and resource-efficient mobile health systems, but processing lengthy clinical records can still impose substantial memory, latency, and energy costs. We develop and evaluate an efficient clinical inference pipeline that reduces the amount of patient-note context while preserving information relevant to patient outcomes. We compare full-note processing, position-based head-tail truncation, and task-aware clinical evidence selection for mortality, 30-day readmission, and ICU length-of-stay predictions. The system leverages three 4B SLMs under zero-shot prompting, in-context demonstrations, and supervised fine-tuning and jointly measures predictive performance, retained context, end-to-end inference latency, throughput, peak memory, and GPU energy. Our task-aware selection reduces note context by 63-91%, substantially reduces peak inference memory, and improves performance in general, while the improvements vary across tasks and adaptations. Our system-level evaluation also shows that context reduction alone does not guarantee efficient deployment: lightweight lexical selection can reduce inference cost, whereas semantic selection overhead can outweigh the savings from processing fewer tokens. Comparisons with 27B-32B models further show that increased model scale does not consistently improve outcome performance under matched adaptation settings. These findings identify context allocation and selection overhead as important systems-level design considerations for deploying SLM-based clinical decision-support workloads on resource-constrained health platforms.
