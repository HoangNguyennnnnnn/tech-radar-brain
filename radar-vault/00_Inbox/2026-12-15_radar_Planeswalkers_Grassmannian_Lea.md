---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17813
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Planeswalkers: Grassmannian Learning for Parameter-Efficient Fine-Tuning

> Nguồn: https://arxiv.org/abs/2612.17813 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17813v1 Announce Type: new 
Abstract: Each task occupies its own region of weight space. A low-rank adapter searches for that region within a subspace of updates. A subspace fixed before training or a frozen output side can miss the region, while a freely learned output subspace (LoRA-FA) costs $nr$ numbers per layer. We formalize the question between these alternatives as a \emph{subspace reachability problem}: given a frozen output subspace, represented by a point on the Grassmannian, and a frozen input window, which updates can inexpensive perturbations of the fixed subspace reach and at what cost?
We solve this problem for \emph{Grassmannian Gain-Core Adapters} (GGCA), $\Delta W=\diag(d)BMA$, obtained by perturbing a frozen factor with a diagonal-plus-low-rank operator. The $n$ gains move $\im(B)$ along an orbit of the Grassmannian that has dimension $n-1$ in generic position, while a core $M$ chooses the map into the moved subspace. We characterize the reachable output factors, degrees of freedom, rank-one updates and the error outside the window that neither gains nor the core can remove. Our family of adapters contains VeRA and yields GGCA V1-V4 and Full GGCA. The parameter budget can be spent on a wide frozen window or on coupling within it. Across vision, language understanding, reasoning with models of up to 14B parameters and editing we investigate various trade-offs between different adapters. Those which move their output subspace and read a wide window are competitive with LoRA, while adapters with a narrow frozen window or a frozen output subspace perform worse.
