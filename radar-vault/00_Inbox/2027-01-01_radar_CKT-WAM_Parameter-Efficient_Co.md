---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2605.06247
published: "Thu, 31 Dec 2026 00:00:00 -0500"
---

# CKT-WAM: Parameter-Efficient Context Knowledge Transfer Between World Action Models

> Nguồn: https://arxiv.org/abs/2605.06247 · 📅 Thu, 31 Dec 2026 00:00:00 -0500

arXiv:2605.06247v2 Announce Type: replace 
Abstract: World action models (WAMs) provide a powerful generative framework for embodied control, yet transferring knowledge across heterogeneous WAMs remains challenging due to mismatched latent interfaces, high adaptation cost, and the rigidity of conventional distillation objectives. We propose CKT-WAM, a parameter-efficient Context Knowledge Transfer framework that transfers teacher WAM's knowledge into a student WAM through a compact context in the text embedding space, rather than output imitation or dense hidden-state matching. Specifically, CKT-WAM extracts intermediate teacher hidden states, reduces the number of tokens via compressors' learnable-query cross attention (LQCA), and transforms them through an always-on generalized adapter, a lightweight router, and sparsely activated specialized adapters. The resulting context is then appended to the student's conditioning textual embeddings, thereby injecting the transferred knowledge into the student with minimal architectural modification. CKT-WAM achieves an overall zero-shot success rate of 86.1% on LIBERO-Plus. Its trainable module contains 187.4 million parameters, equivalent to 1.17% of the combined parameter count of the frozen teacher and student. Across four multi-step manipulation tasks on a real robot, CKT-WAM achieves an average success rate of 83.3%. We release the code in the CKT-WAM repository (https://github.com/YuhuaJiang2002/CKT-WAM).
