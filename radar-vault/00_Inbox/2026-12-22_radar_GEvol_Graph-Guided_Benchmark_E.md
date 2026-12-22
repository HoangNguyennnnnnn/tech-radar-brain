---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29820
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# GEvol: Graph-Guided Benchmark Evolution for Terminal Agents

> Nguồn: https://arxiv.org/abs/2612.29820 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29820v1 Announce Type: new 
Abstract: As terminal agents become increasingly capable, fixed benchmarks may become less effective at distinguishing their performance. Evolving existing tasks introduces new challenges while preserving their original goals and verifiers. However, task complexity depends not only on the requirements introduced, but also on how they are connected through shared resources, operations, and states. Existing evolution methods provide limited guidance for using these dependencies when combining edits. To address this, we propose GEvol, a graph-guided framework for executable task evolution. GEvol constructs grounded task graphs from public task materials to capture dependencies among resources, operations, states, and goals, while a transformation library provides executable edits. By tracing the downstream effects of candidate edits and the dependencies of new requirements, GEvol identifies shared resources and operations to guide edit composition. Selected plans are compiled into consistent task instructions, environment changes, and executable checks. Each evolved task is validated by checking whether a separate constructor can produce a solution that passes both the original and added checks. An independent feedback agent then attempts the validated task, providing execution feedback to guide additional refinement. Experiments on Terminal-Bench 1.0 and 2.1 demonstrate that GEvol generates more challenging executable tasks than existing evolution methods. Our project page is available at https://zhenbangdu.github.io/gevol/.
