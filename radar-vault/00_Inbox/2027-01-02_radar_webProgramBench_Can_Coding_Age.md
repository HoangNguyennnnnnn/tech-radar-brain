---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.44359
published: "2027-01-01T00:00:00.000Z"
signal: hf 22
---

# webProgramBench: Can Coding Agents Reconstruct Live Applications from Scratch via Black-Box Interaction?

> Nguồn: https://arxiv.org/abs/2612.44359 · 📅 2027-01-01T00:00:00.000Z

👍 22 (Hugging Face Daily Papers) · code: https://github.com/NJUNLP/webProgramBench — Coding agents have recently achieved substantial progress in fixing bugs and implementing features within existing repositories, yet building complete real-world applications from scratch remains an open challenge. Existing software-development benchmarks assess only partial aspects of this capability through requirement-driven generation and screenshot-based interface cloning. Their evaluations emphasize visual similarity, selected functional checks, or model-based judgments, leaving room for shortcut solutions that pass evaluation. To address these limitations, we introduce webProgramBench, the first execution-based benchmark for evaluating whether LLMs can reconstruct real-world live applications from scratch through black-box interaction. webProgramBench requires agents to actively explore a live reference application and reconstruct its behavior in a deployable implementation, without access to its source code. To evaluate task performance, we introduce a novel cross-layer protocol that jointly verifies interface, service, and persistence behavior, preventing frontend-only mocks from passing. The benchmark comprises 40 real-world applications spanning six domains, with reference implementations totaling 18,510,582 lines of code. To scale this evaluation, our fully automated pipeline generates 14,302 verified executable tests with 526,229 assertions. Our experiments across five leading LLMs show that frontier LLMs remain far from complete real-world application reconstruction. None of the five models reaches the 95% test pass rate required for near-complete reconstruction on any application. Together, these results establish webProgramBench as a rigorous benchmark for measuring LLM capabilities in autonomous, closed-loop software engineering.
