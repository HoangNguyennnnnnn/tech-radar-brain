---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.25636
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# Apriel Agent Preview: Efficient Post-Training for Enterprise Agents

> Nguồn: https://arxiv.org/abs/2612.25636 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.25636v1 Announce Type: new 
Abstract: We introduce Apriel Agent Preview, an open-weight enterprise agent post-trained from google/gemma4-26B-A4B-it. Our post-training recipe strengthens enterprise performance on a modest compute budget (approximately 12,500 GPU-hours) while retaining the base model's broader capabilities. Our approach focuses on choosing the right tasks and maximizing their supervision signal. We use AutoSynthData, an agentic task generation pipeline that creates verifiable problems targeting specific capability gaps, prioritizing tasks with controlled difficulty to maximize the learnable signals. Using tasks with different difficulties, we stage training so that harder and more specialized tasks build on a shared foundation. Distillation and merging then combine specialist improvements into one model. Apriel Agent outperforms Gemma on single- and cross-application workflows, policy-governed customer service, knowledge-grounded technical support, and spreadsheet analysis. Across workflow automation, enterprise operations, and customer service benchmarks, it surpasses both a peer-sized and a much larger Western open-weight model while retaining Gemma's broader capabilities on control evaluations. We release the model weights under the MIT license alongside an interactive playground for testing Apriel Agent on enterprise applications.
