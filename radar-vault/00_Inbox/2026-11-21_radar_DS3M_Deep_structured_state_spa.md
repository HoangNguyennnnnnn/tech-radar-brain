---
type: rss-capture
created: 2026-11-21
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.25274
published: "Fri, 20 Nov 2026 00:00:00 -0500"
---

# DS3M: Deep structured state space models for nonlinear system identification on modern hardware

> Nguồn: https://arxiv.org/abs/2611.25274 · 📅 Fri, 20 Nov 2026 00:00:00 -0500

arXiv:2611.25274v1 Announce Type: new 
Abstract: Neural state-space identification learns dynamical models from measured inputs and outputs. SUBNET combines this task with an encoder that estimates initial states from short measurement histories. Its continuous-time version requires many successive neural-network evaluations during numerical integration, resulting in slow training speed which is a major limitation for practical use cases. We propose deep structured state space models (DS3M), which combine compact nonlinear dynamical components in parallel and in series. Custom GPU kernels implemented with Triton reduce the launch and memory overhead of their sequential evaluation. We explain this construction, describe a port-Hamiltonian variant, and present various benchmark comparisons of accuracy and training time.
