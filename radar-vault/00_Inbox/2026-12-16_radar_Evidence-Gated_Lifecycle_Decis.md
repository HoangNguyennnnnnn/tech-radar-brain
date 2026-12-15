---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19570
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Evidence-Gated Lifecycle Decision Framework for LoRA Adapter Ecosystems

> Nguồn: https://arxiv.org/abs/2612.19570 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19570v1 Announce Type: new 
Abstract: Enterprise deployments of large language models accumulate LoRA adapters across domains, tasks, and clients. Without lifecycle management, these ecosystems become redundant, costly to serve and evaluate, and mismatched to changing workloads. We propose an Evidence-Gated Lifecycle Decision Framework that recommends CREATE, MERGE, RETIRE, SPLIT, or KEEP. Usage, capability overlap, and drift nominate actions; changes are authorized only if the counterfactual configuration passes per-capability quality-retention gates. Operational cost is considered afterward. Overlap is measured by evaluating every adapter on every capability. Drift is separated into input, output, and quality signals and calibrated against resampling variability. We evaluate four LoRA adapters on Qwen3.5-0.8B across seven capabilities, using a 1,640-example reference workload and an independently curated 500-example comparison workload (8,560 predictions). Cross-evaluation reveals complementary specialists in math (accuracy 0.5160), SynQA (F1 0.6948), and tool calling (AST accuracy 0.8040); three capabilities fall below the quality floors for every adapter. Input and output shifts in paraphrase QA and output shifts in SynQA exceed resampling variability (p = 0.0002). A fixed-threshold SQL alert is driven by one sparse bin (p = 0.035), and no quality score declines significantly. Low usage nominates one adapter for retirement, but it fails replacement gates; the framework returns KEEP despite retirement's lower modeled cost. Cosine similarity of effective weight updates identifies the pair sharing training data but does not reflect functional closeness or replaceability. Results demonstrate an auditable decision layer that blocks cost-attractive, quality-harmful changes. Usage and timing are simulated; production logs, drift attribution, SPLIT candidates, and automated execution with rollback remain future work.
