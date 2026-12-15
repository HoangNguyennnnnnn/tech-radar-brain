---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19722
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Beyond Correctness: Benchmarking and Improving API-Level Efficiency in LLM-Generated Code

> Nguồn: https://arxiv.org/abs/2612.19722 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19722v1 Announce Type: new 
Abstract: Large language models (LLMs) have made substantial progress in code generation, yet functionally correct programs may still incur considerable runtime and memory overhead. Existing studies primarily examine inefficiencies arising from algorithmic and data-structure choices, leaving API selection underexplored as a distinct performance factor. Moreover, the relative efficiency of functionally equivalent APIs may vary with input characteristics, requiring evaluation under controlled, task-specific workloads. We introduce EffiAPI, an executable benchmark for evaluating API efficiency in LLM-generated code. Constructed from real-world performance discussions on Stack Overflow, EffiAPI contains 2,436 tasks in which the surrounding execution context is fixed and performance differences primarily arise from localized API choices. Across 17 proprietary, open-weight, general-purpose, and code-specialized LLMs, our study reveals that, among functionally correct solutions, 25.8% are significantly slower and 29.2% consume significantly more peak traced Python memory than their human-written references. To mitigate this inefficiency, we propose DOVE-API, an execution-guided framework that explores alternative API implementations and distills validated transformations, applicability conditions, and failure modes into an evolving natural-language skill. Across five backbone LLMs and six baselines, DOVE-API outperforms every baseline on average across backbones, with relative gains of at least 17.4% in runtime OverallEff and 14.7% in memory OverallEff.
