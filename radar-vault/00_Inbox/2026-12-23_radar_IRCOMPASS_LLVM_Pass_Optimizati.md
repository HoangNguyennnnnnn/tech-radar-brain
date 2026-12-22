---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32574
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# IRCOMPASS: LLVM Pass Optimization through Hierarchical Agents and IR Reanalysis

> Nguồn: https://arxiv.org/abs/2612.32574 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32574v1 Announce Type: new 
Abstract: Selecting effective compiler pass pipelines can improve program performance beyond standard optimization levels. However, existing approaches make limited use of program-specific compiler analyses to coordinate pass decisions across LLVM's hierarchy as transformations reshape the intermediate representation (IR). We present IRCompass, a hierarchical multi-agent framework that uses general purpose large language models (LLMs) to synthesize LLVM pass pipelines without task-specific training. IRCompass selects relevant compiler analyses and combines their results with a knowledge base of pass semantics, dependencies, and legal scopes to guide optimization. A global planner coordinates Module, CGSCC, Function, and Loop agents, whose proposals are composed and validated under LLVM's New Pass Manager. After evaluating candidates on the target hardware, IRCompass reanalyzes the retained transformed IR and combines the updated compiler evidence with measured outcomes to revise subsequent scope and pass choices. This allows the search to revisit optimization opportunities exposed by earlier transformations. We implement IRCompass using LLVM and evaluate it on an x86-64 workstation and an embedded ARM64 device. Among the evaluated methods, IRCompass achieves the highest observed geometric-mean speedups over LLVM -O3: 1.091x on x86-64 and 1.085x on ARM64.
