---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17604
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Starved by Attention: Mitigating Silent Expert Death in Sparse MoEs via Transient Language-Modeling Auxiliary Loss

> Nguồn: https://arxiv.org/abs/2612.17604 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17604v1 Announce Type: new 
Abstract: Sparse mixture-of-experts (MoE) language models can lose functional use of entire lower-layer routed-expert banks during pretraining behind smooth loss curves and balanced steady-state routing---a failure mode we call silent expert death. Observing that these collapsed early layers receive severely weakened learning signals after a brief initial window, we introduce Language Modeling Loss as an Auxiliary Loss (LLAL), which attaches a temporary next-token prediction loss---reusing the primary output head---to the first MoE layer at the start of training and removes it entirely thereafter. Adding less than 0.4% extra training FLOPs at scale and zero permanent parameters or inference cost, LLAL yields a $1.20\times$ improvement in computation efficiency according to our fitted scaling law, consistently improves downstream accuracy up to 180B parameters, and also significantly improves router load balance without targeting routing directly. We trace both silent expert death and LLAL's effectiveness to attention starvation coupled with Pre-Norm gradient dilution---a mechanism confirmed by sublayer gradient dissections and temporary narrow sliding-window attention probes.
