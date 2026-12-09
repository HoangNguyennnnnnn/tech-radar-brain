---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2604.06896
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# VertAX: a differentiable vertex model for learning epithelial tissue mechanics

> Nguồn: https://arxiv.org/abs/2604.06896 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2604.06896v2 Announce Type: replace 
Abstract: Epithelial tissues reshape through local mechanical interactions among cells, a process well captured by vertex models. However, their many parameters make inference from data and design of target behaviors challenging. We introduce VertAX, a differentiable JAX-based framework that unifies forward simulation, parameter inference and inverse design within bilevel optimization, with user-defined energies and costs. We benchmark three strategies for differentiating through mechanical equilibrium (automatic differentiation, implicit differentiation and equilibrium propagation) and find that they generally recover parameters equally well and differ mainly in computational cost. Parameter inference can be limited by mechanical equilibrium, which amplifies small geometric errors, an effect compensated by truncated relaxations or Hessian-weighted costs. We demonstrate VertAX's potential on force inference from microscopy images and on the inverse design of tissue shape, patterning and stiffness. By bringing differentiability to vertex models, VertAX lays the groundwork for learning tissue morphogenesis from data and for engineering tissues in silico.
