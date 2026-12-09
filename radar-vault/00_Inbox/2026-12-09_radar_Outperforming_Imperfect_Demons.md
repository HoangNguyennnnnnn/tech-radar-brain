---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.11761
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Outperforming Imperfect Demonstrator: Investigating Preference Integration in Adversarial Imitation Learning

> Nguồn: https://arxiv.org/abs/2612.11761 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.11761v1 Announce Type: cross 
Abstract: Demonstrations and preferences offer complementary forms of supervision in settings where environmental rewards are sparse or unavailable. Demonstrations provide explicit behavioral guid- ance, while preferences offer comparative feedback over pairs of trajectories. Most prior work assumes access to optimal teachers for single or both modalities, an assumption that is unrealistic in practice. We study the joint integration of sub-optimal demonstra- tions and preferences within an Adversarial Imitation Learning (AIL) framework, investigating how and at which stages preference signals derived from a sub-optimal reward model trained online or offline can most effectively complement sub-optimal behavioral demonstrations. To this end, we propose a principled multi-level integration operating at three levels: (i) data level, where demon- stration trajectories are reweighted via a preference-derived dis- tribution; (ii) discriminator level, where discriminator updates are softly regularized toward preference model scores to reduce the in- fluence of sub-optimal demonstrations; and (iii) policy level, where the value estimator is regularized to align with preference model signals, steering policy optimization toward preferred behavior. Ex- periments across five challenging continuous-control benchmarks from MuJoCo and Meta-World demonstrate that integration across discriminator and data significantly improves policy learning over prior non-preference and partial-preference baselines, under highly sub-optimal dual supervision.
