---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14457
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Beyond Closed Vocabularies:A Benchmark for Continual Knowledge Tracing

> Nguồn: https://arxiv.org/abs/2612.14457 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14457v1 Announce Type: new 
Abstract: Knowledge tracing estimates learner knowledge from educational interaction sequences. Online platforms continually introduce new exercises, yet standard benchmarks rarely specify when an exercise identity becomes directly addressable over time. Under the same chronological split, building a global item index in advance versus expanding the vocabulary through training history alters identity exposure at each evaluation boundary. We formalize this distinction through a dynamic item-incremental benchmark that expands the visible item vocabulary only through permitted training history and audits old, newly visible, and unseen target items at each task boundary. Comparisons holding item inputs, model capacity, and training schedules fixed show near-zero aggregate differences between global and shared Out-Of-Vocabulary (OOV) policies, establishing that item-identity visibility is a protocol contract to declare explicitly rather than infer from score gaps. Under this strict boundary-visible protocol, sequential fine-tuning leaves a cumulative-support gap relative to retraining on all permitted historical data. We examine Student-State Trajectory Distillation (STTD), which matches recurrent hidden states across valid timesteps on historical probe sequences, to test whether preserving state trajectories recovers this support. Across matched five-seed boundary evaluations, STTD shows strong stream and scoring-unit dependence: it improves ranking on the multi-skill expanded Assist2009 stream, yields no confirmed gain on Assist2012, and reverses sign on Assist2009 under single-row item-log deduplication. Mechanism diagnostics show that reducing hidden-state drift does not guarantee improved historical prediction. Together, the protocol, matched controls, and diagnostic boundaries provide an auditable foundation for continual knowledge tracing under expanding item spaces.
