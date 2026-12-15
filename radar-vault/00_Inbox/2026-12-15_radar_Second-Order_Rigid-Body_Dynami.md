---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17758
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Second-Order Rigid-Body Dynamics Derivatives: A Recursive Method for the Vector-Tensor Product

> Nguồn: https://arxiv.org/abs/2612.17758 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17758v1 Announce Type: new 
Abstract: Trajectory optimization and other methods that optimize under dynamics constraints often require second derivatives of the rigid-body dynamics. For inverse dynamics, the full second-order derivatives form a rank-three tensor with $O(Nd^2)$ nonzero entries for a system with $N$ bodies and a kinematic tree of depth $d$. However, optimization typically only needs the product of this tensor with a fixed vector of multipliers. This paper presents a recursive algorithm that computes this vector-tensor product for inverse dynamics in $O(Nd)$, without ever forming the tensor itself, and extends it to forward dynamics via the chain rule. The algorithm is derived using a global factorization of the equations of motion. For the 50-DoF Talos robot, it is ${\approx}16\times$ faster than the full second-order tensor method for inverse dynamics and ${\approx}60\times$ faster for forward dynamics.
