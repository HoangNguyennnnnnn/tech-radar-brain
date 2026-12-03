---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02462
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# SympNO: Intrinsic structure-preserving symplectic neural operator for Hamiltonian PDEs

> Nguồn: https://arxiv.org/abs/2612.02462 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02462v1 Announce Type: new 
Abstract: We propose an intrinsically structure-preserving symplectic neural operator for learning the flow maps of Hamiltonian PDEs. Conventional symplectic neural networks, such as G-SympNet, preserve symplecticity by composing maps that alternately update either the coordinate or the momentum variable using the gradient of a scalar potential. Originally designed for finite-dimensional Hamiltonian ODEs, G-SympNet performs poorly in our experiments when applied to spatial discretizations of Hamiltonian PDEs. To accommodate mappings between infinite-dimensional function spaces, we extend the G-SympNet construction into an operator setting by replacing the finite-dimensional gradient module in each symplectic shear map with an FNO-style functional gradient module, and refer to the resulting symplecticity-preserving neural operator architecture as SympNO. We further prove that SympNO can approximate the fixed-time flow maps of autonomous Hamiltonian PDEs to arbitrary accuracy under certain assumptions. The numerical experiments on Hamiltonian PDEs, including the wave equation, the Klein--Gordon equation, and the Schr\"odinger equation, show that SympNO outperforms G-SympNet, FNO, and another recent symplectic neural operator (SNO) in terms of both one-step and long-time prediction accuracy.
