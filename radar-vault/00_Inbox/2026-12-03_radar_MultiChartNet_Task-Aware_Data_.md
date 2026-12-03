---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02690
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# MultiChartNet: Task-Aware Data Generation for Multi-Panel Chart Understanding

> Nguồn: https://arxiv.org/abs/2612.02690 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02690v1 Announce Type: new 
Abstract: Understanding multi-panel charts requires vision-language models (VLMs) to integrate information across related views and perform complex reasoning beyond individual chart interpretation. However, large-scale, grounded supervision aligned with cross-panel reasoning tasks remains limited. We introduce MultiChartNet, a large-scale dataset for multi-panel chart understanding, constructed from real-world tables through task-aware semantic view planning. Rather than generating charts independently, our planner selects and organizes source-table information into complementary views according to learning objectives. These views are rendered into coordinated multi-panel charts using executable plotting code, while inter-view semantic relationships and rationales guide QA generation, and source-cell references enable answer computation and verification. This framework supports scalable, verifiable supervision across five task families: reconstruction, summarization, comparison, compositional reasoning, and verification. MultiChartNet contains 2.4 million training examples derived from 292,341 real-world tables, with automated checks for numerical consistency and visual quality. Experiments across three VLM families demonstrate that both task-specific and joint training improve chart understanding, particularly cross-panel compositional reasoning. Compact models trained on MultiChartNet outperform substantially larger open-weight models on our test set and show promising transfer to public chart benchmarks. The dataset will be publicly available to the research community at: https://huggingface.co/datasets/ibm-granite/ChartNet/viewer/multichart.
