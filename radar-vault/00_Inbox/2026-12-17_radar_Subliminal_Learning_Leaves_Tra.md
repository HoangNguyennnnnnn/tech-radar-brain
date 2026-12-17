---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23168
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Subliminal Learning Leaves Traceable Representations in MNIST Autoencoders

> Nguồn: https://arxiv.org/abs/2612.23168 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23168v1 Announce Type: new 
Abstract: Knowledge distillation is a widely adopted technique that allows us to efficiently produce cheaper but capable student models from expensive-to-deploy teacher models. However, this can induce a side effect where the student inherits traits from the teacher that were not the intended objective of the distillation, through a phenomenon called subliminal learning. In this short note, we study an auxiliary-logit distillation setup of subliminal learning, similar to prior studies. Using gradient routing, we demonstrate that in an MNIST autoencoder, a student trained only to imitate auxiliary logits on random noise inputs subliminally acquires reconstruction-relevant information and teacher-specific representation in its encoder representation. Where prior work demonstrates transfer of behavioral traits via classifier performance, our result shows that a mechanistic representation trait is also transmitted and furthermore, we demonstrate that it can be used to trace back the teacher model by comparing their internal representations.
