---
type: rss-capture
created: 2026-12-05
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.06067
published: "Fri, 04 Dec 2026 00:00:00 -0500"
---

# Scaling Neural Network Verification with Distributed $\alpha\beta$-CROWN

> Nguồn: https://arxiv.org/abs/2612.06067 · 📅 Fri, 04 Dec 2026 00:00:00 -0500

arXiv:2612.06067v1 Announce Type: new 
Abstract: Neural network verification provides formal guarantees on model behavior, yet hard verification problems still take hours to days because state-of-the-art verifiers cannot make effective use of the many GPUs available today. The core components in neural network verifiers, including bound propagation and branch-and-bound, are challenging for scaling: bound propagation produces linear bounds far larger than the network itself, and branch-and-bound explores a search tree that is unpredictable and revealed only at runtime. We present Distributed $\alpha\beta$-CROWN, which parallelizes bound propagation across GPUs by bounding objectives, keeps the memory of $\alpha$-CROWN's slope optimization bounded across its dependent bound passes, and scales branch-and-bound with a global search frontier that decouples the order of domains from their data. On 32 NVIDIA B200 GPUs, Distributed $\alpha\beta$-CROWN certifies Lyapunov neural controllers about $30\times$ faster, reducing verification time from up to two days to 90 minutes, and accelerates CROWN bound computation on VGGNet by about $27\times$. With eight GPUs, parallel $\alpha$-CROWN certifies five new VGGNet robustness properties on which $\alpha$-CROWN runs out of memory on one GPU. On 24 L40S GPUs, parallel CROWN accelerates bound computation on a 450M-parameter vision-language-action model by $20\times$, certifying that the actions of SmolVLA stay within $2\times10^{-3}$ of their nominal values under $\ell_\infty$ perturbations of radius $10^{-4}$ to the robot state.
