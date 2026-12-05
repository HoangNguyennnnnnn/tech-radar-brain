---
type: rss-capture
created: 2026-12-05
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.05380
published: "Fri, 04 Dec 2026 00:00:00 -0500"
---

# EchoMem: Evaluating Implicit Associations in Long-Term Conversational Assistants

> Nguồn: https://arxiv.org/abs/2612.05380 · 📅 Fri, 04 Dec 2026 00:00:00 -0500

arXiv:2612.05380v1 Announce Type: new 
Abstract: Memory systems help conversational assistants personalize responses using past interactions. However, the connection between a past memory and the current request is often unstated. This unstated connection is known as an implicit association. Existing benchmarks cover a limited range of implicit association types. They also provide limited evaluation across the memory pipeline. To address these gaps, we introduce EchoMem, a benchmark of 1,309 instances with conversation histories up to 193K tokens. Drawing on regulatory focus theory, EchoMem organizes implicit associations into constraint-oriented (C) and optimization-oriented (O) categories across nine subtypes. Each instance pairs a current request with a target memory and a bridging relation that explains why the memory should inform the response. For evaluation, instance-specific rubrics score end-to-end responses, while stage-wise metrics assess memory retention, delivery, and utilization. We evaluate 11 systems spanning four memory architecture families. On average, systems retain 98.1% of eligible target memories in the store but achieve an effective delivery rate of only 52.4%. Even after full delivery, memories are not always effectively utilized, with C associations achieving higher utilization than O associations. Our code and benchmark are available at https://github.com/Collab-Gen/EchoMem.
