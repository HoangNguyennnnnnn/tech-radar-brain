---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29460
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Quantum-Inspired Contrastive Mixture-of-Experts for Continuous Control

> Nguồn: https://arxiv.org/abs/2612.29460 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29460v1 Announce Type: new 
Abstract: Mixture-of-Experts (MoE) architectures have been empirically demonstrated to be an effective paradigm for scaling up deep neural network parameters in LLMs. But these gating mechanisms frequently suffer from expert collapse, redundant representations for continuous control tasks under non-stationary environments. Drawing inspiration from quantum mechanics, this work proposes the quantum-inspired Contrastive Mixture-of-Experts (CMoE) with a novel spectral routing mechanism driven by the eigenvalues of a learnable gating density matrix. Experts of CMoE are partitioned into positive and negative functional components. To regulate expert training and guarantee computation stability, a three-component learning objective is further proposed: (i) a common task-specific prediction loss, (ii) constraint enforcing orthogonality between positive and negative experts, and (iii) a novel contrastive spectral entropy derived from von Neumann entropy and quantum relative entropy. CMoE is further empirically evaluated by integrating it into the Soft Actor-Critic (SAC) algorithm to replace policy and value networks on challenging continuous control benchmarks of Gymnasium MuJoCo. Extensive experimental evaluations demonstrate that CMoE achieves stable parameter scaling and significantly enhance performance robustness in the presence of environment non-stationarity.
